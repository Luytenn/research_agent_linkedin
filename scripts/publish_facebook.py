#!/usr/bin/env python3
"""Publish one approved draft to a Facebook Page via the Meta Graph API.

Safety gates (all must pass before any network call that publishes):
  1. --publish flag is given. Without it the script is a dry run and prints the payload.
  2. The draft is not already published (metadata status/published), and either
     config/publish_policy.json has facebook_auto_publish=true (standing approval from Juan),
     or output/<draft>/metadata.json has approval.approved == true and approval.approved_by set.
  3. For per-draft approval, approval.post_sha256 must equal the SHA-256 of the current
     linkedin_post.md, so any edit after approval invalidates it.

Environment:
  FB_PAGE_ID            numeric Page id
  FB_PAGE_ACCESS_TOKEN  Page access token with pages_manage_posts and pages_read_engagement
  GRAPH_API_VERSION     optional, default v26.0

Usage:
  python3 scripts/publish_facebook.py --draft output/2026-12-08-compose           # dry run
  python3 scripts/publish_facebook.py --draft output/2026-12-08-compose --publish
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

GRAPH = os.environ.get("GRAPH_API_VERSION", "v26.0")
FB_CAPTION_LIMIT = 63206  # Facebook post text limit


def die(msg, code=1):
    print(msg, file=sys.stderr)
    sys.exit(code)


POLICY = Path(__file__).resolve().parent.parent / "config" / "publish_policy.json"


def auto_publish_granted() -> bool:
    try:
        return json.loads(POLICY.read_text(encoding="utf-8")).get("facebook_auto_publish") is True
    except (OSError, ValueError):
        return False


def load_approval(draft: Path, post_text: str) -> dict:
    meta = json.loads((draft / "metadata.json").read_text(encoding="utf-8"))
    if meta.get("published") is True or meta.get("status") == "published":
        die("Already published; refusing to post twice.", 4)
    approval = meta.get("approval") or {}
    if auto_publish_granted():
        # Standing approval from config/publish_policy.json covers new drafts.
        return meta
    if approval.get("approved") is not True or not approval.get("approved_by"):
        die("Not approved: metadata.json needs approval.approved=true and approval.approved_by.", 3)
    digest = hashlib.sha256(post_text.encode("utf-8")).hexdigest()
    if approval.get("post_sha256") != digest:
        die("Approval does not match the current linkedin_post.md (text changed or hash missing).", 3)
    return meta


def multipart(fields: dict, file_field: str, file_path: Path):
    boundary = uuid.uuid4().hex
    body = bytearray()
    for name, value in fields.items():
        body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n{value}\r\n".encode()
    body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"{file_field}\"; "
             f"filename=\"{file_path.name}\"\r\nContent-Type: image/png\r\n\r\n").encode()
    body += file_path.read_bytes()
    body += f"\r\n--{boundary}--\r\n".encode()
    return bytes(body), f"multipart/form-data; boundary={boundary}"


def publish(page_id: str, token: str, caption: str, image: Path) -> dict:
    url = f"https://graph.facebook.com/{GRAPH}/{page_id}/photos"
    body, ctype = multipart({"caption": caption, "published": "true", "access_token": token},
                            "source", image)
    req = urllib.request.Request(url, data=body, headers={"Content-Type": ctype}, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--draft", required=True, help="Draft folder, e.g. output/2026-12-08-compose")
    p.add_argument("--publish", action="store_true", help="Actually publish. Without it: dry run.")
    a = p.parse_args()

    draft = Path(a.draft)
    post_path, image_path = draft / "linkedin_post.md", draft / "generated_image.png"
    if not post_path.exists() or not image_path.exists():
        die("Draft needs linkedin_post.md and generated_image.png.")
    caption = post_path.read_text(encoding="utf-8")
    if len(caption) > FB_CAPTION_LIMIT:
        die("Post exceeds Facebook's text limit.")
    meta = load_approval(draft, caption)

    if not a.publish:
        print(json.dumps({"dry_run": True, "endpoint": f"/{GRAPH}/<FB_PAGE_ID>/photos",
                          "approved_by": meta["approval"]["approved_by"],
                          "image": str(image_path), "caption_chars": len(caption)}, indent=2))
        return

    page_id, token = os.environ.get("FB_PAGE_ID"), os.environ.get("FB_PAGE_ACCESS_TOKEN")
    if not page_id or not token:
        die("Set FB_PAGE_ID and FB_PAGE_ACCESS_TOKEN.", 2)
    try:
        result = publish(page_id, token, caption, image_path)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        body = body.replace(token, "REDACTED")
        die(f"Graph API error: HTTP {e.code}: {body[:800]}", 1)
    except Exception as e:
        die(f"Graph API error: {e}", 1)

    meta["status"] = "published"
    meta["published"] = True
    meta["publication"] = {"platform": "facebook", "post_id": result.get("post_id") or result.get("id"),
                           "at": datetime.now(timezone.utc).isoformat()}
    (draft / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
