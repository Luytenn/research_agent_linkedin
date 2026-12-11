# Research: Android audio glasses, spoken notifications and per-device permissions (2026-12-11)

## Why this topic
Fresh (Dec 10) Android Developers Blog post plus consumer launch of Google intelligent eyewear (Gentle Monster, Warby Parker, built with Samsung). Android XR / glasses not covered in memory/topics.md in the last 30 days.

## Facts (from sources)
- Eyewear on sale Dec 10, 2026; open-ear speakers, 12 MP camera, touch gestures, voice (Gemini). Gemini on glasses available in U.S. and Korea [5].
- Blog: audio experiences built with existing Android tools; Jetpack Projected lets a phone app drive experiences on connected glasses; updated permissions flow; XR agent skills v1.0.25; ML Kit GenAI TTS (offline), Gemini Live API via Firebase AI Logic, earcons guidance, ML Kit speech recognition, Gemini Nano 4/ML Kit/MediaPipe on device; Android XR Emulator simulates hotwords and touchpad gestures; XR Museum Audio Tour sample runs offline after download (Gemini Nano via Prompt API, GenAI speech recognition + TTS, barcode scanning, object detection, MediaPipe Image Embedder). Pixel, Samsung and iPhone at launch; iOS SDK in 2027 [1].
- Spoken notifications (Beta) on audio glasses: channel IMPORTANCE_DEFAULT/HIGH/MAX (users can limit to HIGH/MAX in Glasses app), phone locked, not ongoing; MessagingStyle parsed (body, senders, group name); Standard uses title + text; readout condensed if body > 140 chars; RemoteViews not bridged; per-app notifications off by default unless on "Suggested" list; phone DND suppresses glasses [2].
- Display glasses (Preview): HIGH/MAX, non-empty title, not FLAG_LOCAL_ONLY; direct reply for MessagingStyle [2].
- Glasses camera is a glasses-specific runtime permission even if phone has CAMERA; ProjectedActivityCompat.requestPermissions from projected activity, or requestPermissions(..., deviceId) from phone activity; spoken prompt on glasses, dialog on phone; may throw IllegalStateException [3].
- Jetpack Projected latest 1.0.0-alpha15 (Nov 18, 2026), no beta/stable [4].

## Contradictions
- Blog [1] says bridging requires "high or max importance"; notification docs [2] list DEFAULT too for spoken notifications. Post states both and recommends high.

## Opinions (ours)
- Notification channel design becomes UI design on display-less glasses; alpha library implies API churn.
