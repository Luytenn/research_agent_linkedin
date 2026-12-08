#!/usr/bin/env python3
"""Generate a 16:9 image. Exit 0 on success, 2 if no provider is configured, 1 on API error."""
import argparse, base64, json, os, sys, urllib.request

def post(url, headers, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)

def openai(prompt, key):
    data = post("https://api.openai.com/v1/images/generations",
                {"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                {"model": "gpt-image-1", "prompt": prompt, "size": "1536x1024", "n": 1})
    return base64.b64decode(data["data"][0]["b64_json"]), "openai/gpt-image-1"

def gemini(prompt, key):
    model = os.environ.get("IMAGEN_MODEL", "imagen-4.0-generate-001")
    data = post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:predict",
                {"x-goog-api-key": key, "Content-Type": "application/json"},
                {"instances": [{"prompt": prompt}], "parameters": {"sampleCount": 1, "aspectRatio": "16:9"}})
    return base64.b64decode(data["predictions"][0]["bytesBase64Encoded"]), f"google/{model}"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--prompt", required=True)
    p.add_argument("--out", required=True)
    a = p.parse_args()
    if os.environ.get("OPENAI_API_KEY"):
        fn, key = openai, os.environ["OPENAI_API_KEY"]
    elif os.environ.get("GEMINI_API_KEY"):
        fn, key = gemini, os.environ["GEMINI_API_KEY"]
    else:
        print("No image provider configured (set OPENAI_API_KEY or GEMINI_API_KEY)", file=sys.stderr)
        sys.exit(2)
    try:
        img, provider = fn(a.prompt, key)
    except Exception as e:
        print(f"Image API error: {e}", file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "wb") as f:
        f.write(img)
    print(json.dumps({"provider": provider, "path": a.out}))

if __name__ == "__main__":
    main()
