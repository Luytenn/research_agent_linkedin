On display-less smart glasses, your app's notification channel is the user interface.

Google's intelligent eyewear from Gentle Monster and Warby Parker went on sale on December 10, and the Android Developers Blog published the developer side the same day. The glasses have open-ear speakers, a camera, touch and voice. Your phone app is the host.

What I'd check first:

1. Notifications are read aloud, not rendered. Among other criteria, spoken notifications (Beta) need a locked phone and a non-ongoing notification. The docs accept default, high or max channel importance (the blog says high or max, so use high), and users can limit readouts to high or max. MessagingStyle is parsed into sender, group name and body. Standard style gives title and text. Gemini Live condenses the readout past 140 characters. Custom RemoteViews notifications aren't bridged.

2. Users have to opt your app in. Per-app glasses notifications are off by default unless your app is on the "Suggested" list, and phone Do Not Disturb applies to the glasses too.

3. Permissions are per device. Camera access on the glasses is a glasses-specific runtime permission, even if your phone app already holds CAMERA. From a projected activity, use ProjectedActivityCompat.requestPermissions, or pass the projected device ID to requestPermissions from a phone activity. The glasses give a spoken prompt and the actual dialog appears on the phone.

4. The library is still alpha. Jetpack Projected, which lets your phone app drive experiences on connected glasses, is at 1.0.0-alpha15 (November 18). Plan for API churn.

The sample is worth a look: the XR Museum Audio Tour runs fully offline after download, with Gemini Nano through the ML Kit GenAI Prompt API, ML Kit GenAI speech recognition and text-to-speech, and MediaPipe Image Embedder. The Android XR Emulator pairs virtual glasses with a phone and simulates hotwords and touchpad gestures.

Takeaways:
- Audit your channels: importance, titles, MessagingStyle over custom layouts.
- Write notification text that still makes sense spoken, ideally under 140 characters.
- Treat the glasses as a second device for permissions.

Which of your app's notifications would you actually want read into someone's ear?

#AndroidDev #AndroidXR #Kotlin #Notifications #MLKit #OnDeviceAI

Sources:
1. Android Developers Blog, Dec 10, 2026: https://developer.android.com/blog/posts/start-building-audio-experiences-for-intelligent-eyewear-today
2. Notification behavior for glasses (Android docs): https://developer.android.com/develop/xr/jetpack-xr-sdk/glasses/notifications/behavior
3. Request hardware permissions (Android docs): https://developer.android.com/develop/xr/jetpack-xr-sdk/request-hardware-permissions
4. Jetpack XR Projected release notes: https://developer.android.com/jetpack/androidx/releases/xr-projected
5. Google Blog, Dec 10, 2026: https://blog.google/innovation-and-ai/technology/xr-ar/google-intelligent-eyewear-on-shelf/
