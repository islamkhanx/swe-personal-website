import os


def chromium_launch_options():
    # Run entirely inside the local process when the OS cannot launch child renderers.
    if os.getenv("VOICE_SINGLE_PROCESS_CHROMIUM") != "1":
        return {}
    return {"args": ["--single-process", "--in-process-gpu", "--disable-gpu", "--disable-breakpad",
                     "--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream",
                     "--use-fake-ui-for-media-stream", "--disable-audio-output"]}
