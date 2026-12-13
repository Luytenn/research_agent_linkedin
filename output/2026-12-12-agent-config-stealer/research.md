# Research: Infostealers now take coding agents' config folders (Mops Stealer, TrojanPony)

Date (America/Lima): 2026-12-12. Category: AI Agents.

## Why this topic
Not covered in memory/topics.md (no Mops Stealer or TrojanPony entry). Related past topics cover prompt injection
and agent logs, but not commodity malware harvesting agent credential folders. New primary report (Socket, Dec 7).

## Facts (with source)
- Socket (Dec 7): at least 3,560 repositories, 350+ accounts, 220 lure families; 104 unique ZIP archives from 500+ repos;
  at least 2,446 downloads shown by GitHub; 112 repos and 150+ accounts removed within 36 hours of the first lure. [1]
- Socket: stealer "simply extracts the entire" %USERPROFILE%\.claude, %USERPROFILE%\.codex, %USERPROFILE%\.gemini folders. [1]
- Socket: lure examples for local AI tools (comfyui-...-flux-local-ai-generator-de, ollama-anythingllm-...-pl); "any download that comes
  with its own password should be treated as hostile"; stars, forks and recent commits "are not evidence that a project is real". [1]
- Socket: AIR Security reported a separate campaign via fake AI coding skills on Nov 26, same infrastructure; fake libcurl.dll. [1]
- Help Net (Dec 9): ~95% of repos appeared within a 22-hour window Nov 24-25; ZIP ~5 MB, password "2026"; Rust Windows installer;
  lures game cheats, Roblox executors, local AI tools, emulators, crypto bots; download count does not confirm infections. [2]
- Dark Reading (Nov 30) on AIR Security TrojanPony: 487 public repos affected as of Nov 26; fake copies of ponytail-improved,
  andrej-karpathy-skills etc.; renamed Notepad++ updater sideloads malicious libcurl.dll -> MopsStealer; stolen GitHub tokens used to
  compromise repos and expose CI/CD secrets; stars 175 -> 567 in a week; Detectify CEO: "Treat skills like any other dependency." [3]
- Claude Code docs: macOS Keychain (file fallback ~/.claude/.credentials.json mode 0600 when Keychain rejects write); Linux
  ~/.claude/.credentials.json 0600; Windows %USERPROFILE%\.claude\.credentials.json; config dir has settings, session history and
  login; apiKeyHelper for short-lived tokens from a vault. [4]
- Codex docs: file storage = plaintext ~/.codex/auth.json under CODEX_HOME; options file | keyring | auto | ephemeral;
  "treat ~/.codex/auth.json like a password: it contains access tokens." [5]

## Opinions / interpretation (marked as such in the post)
- "Your coding agent's home folder is now a credential store" and the four recommendations are the author's take.
- Detectify CEO quote is opinion, reported by Dark Reading.

## Not verified / excluded
- Contents of .gemini folder (not checked against official Gemini CLI docs): post does not describe it.
- Whether Socket's report says what the .claude/.codex folders contain: it does not; contents come from vendor docs.
