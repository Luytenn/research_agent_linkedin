SmileID's identity checks run on 18,000+ Android device types, many with 1 GB of RAM or less. The fix for their camera crashes was not a device list. It was a few defaults.

SmileID verifies identities for banking and SIM registration, and Android is 85% of its target device market. Google's Android Developers Blog published their CameraX case study on November 11. Before the move, the team fought stretched previews, rotated sensors, OEM-specific bugs and out-of-memory crashes on low-RAM phones. Many checks fell back to uploading a static photo.

What they changed, per the case study:

- Two use cases bound to one lifecycle: Preview to guide the user, ImageAnalysis to run liveness and face checks on the device.
- A ResolutionSelector with a bounded target (1200x900 in the sample) and a fallback rule, instead of the largest frame the sensor offers.
- STRATEGY_KEEP_ONLY_LATEST, so a slow phone drops stale frames instead of queuing them.
- Crop the face and compress on the device, so the upload stays the size it was before.
- No per-device patches: CameraX applies its own device quirk workarounds, and Google tests the library daily on 190+ physical models.

The reported results: 160 million+ verifications, a 20% higher pass rate in apps using their SDKs, 4x more pixels in selfie and liveness captures, and SDK adoption up 20x by year two. These are self-reported in a Google-published case study, so read them as direction, not a controlled experiment.

My takeaway for anyone shipping camera features on the long tail of Android:

1. Pick the resolution your analyzer needs and set it explicitly. ImageAnalysis targets 640x480 by default, and "max" is a memory bill on a 1 GB phone.
2. Keep the default non-blocking backpressure unless you truly need every frame. STRATEGY_BLOCK_PRODUCER stalls every bound use case, Preview included, when its queue fills.
3. Close every ImageProxy in a finally block. CameraX stops delivering frames until you do.
4. Before writing a device-specific workaround, check whether the library already ships one.

How do you test camera code on low-end devices you can't buy?

#AndroidDev #CameraX #Kotlin #MobileEngineering #Android

Sources:
1. How SmileID Scaled Identity Verification to 18,000+ Android Device Types with CameraX (Android Developers Blog, Nov 11, 2026): https://developer.android.com/blog/posts/smileid-camerax-android-identity-verification
2. Image analysis, CameraX documentation (Android Developers, updated Dec 1, 2026): https://developer.android.com/media/camera/camerax/analyze
3. Better device compatibility with CameraX (Android Developers Blog, Oct 26, 2022): https://android-developers.googleblog.com/2022/10/better-device-compatibility-with-camerax.html
