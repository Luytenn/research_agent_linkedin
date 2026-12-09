Android's OpenGL ES is no longer getting new features. Google's docs now call Vulkan "the primary low-level graphics API on Android," and a Dec 2 post from the Play team shows what the switch is worth in production.

The case studies are hard to ignore. Square Enix moved Dragon Quest Walk from OpenGL ES 3 to Vulkan after eight years of live operation. Frames missing the 60 fps target fell from 59% to 4% (measured with the frame cap unlocked), and battery use dropped 12% in automated tests.

Vertigo Games saw median frame time on a mid-range Adreno 618 device fall from 21.8 ms to 17.9 ms in Critical Strike. Building pipeline state objects before a match cut frames over 50 ms in a player's first match by 82%. They also report day-1 retention up 1.2 points.

The roadmap matters even if you never write a shader. Android 15 and up includes ANGLE, which runs OpenGL ES on top of Vulkan. Google says it will ship ANGLE as the GL system driver on more new devices, with the expectation that OpenGL ES will ultimately be available only through ANGLE. GLES still works, but the native driver path is shrinking.

What I would do this quarter on an Android game or GPU-heavy app:

• New project: start on Vulkan. Unity and Unreal already default to it on compatible devices.
• Existing GLES title: gate Vulkan per device with VkQuality. It keeps devices on Android 9 or older, or without Vulkan 1.1, on OpenGL ES, and its recommendation list can be updated without a new build.
• Legacy engine you can't port yet: test with ANGLE now. On Android 17+ a manifest flag tells the system you prefer it.
• Either way, pre-compile shaders and pipelines at load time. The 82% stutter cut came from that, not from the API switch alone.

Keep in mind these are studio-reported numbers published by Google, not independent benchmarks. Measure on your own device matrix before you promise anything.

Is your team still shipping a GLES-only renderer, and what is blocking the move?

#AndroidDev #Vulkan #GameDev #Performance #MobileDevelopment

Sources:
1. Vulkan: The Essential Standard for High-Performance Android Gaming, Android Developers Blog (2026-12-02): https://developer.android.com/blog/posts/vulkan-high-performance-android-gaming
2. Vulkan overview, Android Developers (updated 2026-10-08): https://developer.android.com/games/develop/vulkan/overview
3. VkQuality Unity engine plugin, Android Developers (updated 2026-10-23): https://developer.android.com/games/engines/unity/unity-vkquality
