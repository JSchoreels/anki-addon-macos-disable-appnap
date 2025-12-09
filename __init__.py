import sys

if sys.platform == "darwin":
    try:
        from aqt._macos_helper import macos_helper as h
        if hasattr(h, 'disable_appnap'):
            h.disable_appnap()
            print("[Disable App Nap] Successfully disabled App Nap on macOS")
        else:
            print("[Disable App Nap] disable_appnap() not available in this Anki version")
    except ImportError:
        print("[Disable App Nap] _macos_helper not available in this Anki version")
    except Exception as e:
        print(f"[Disable App Nap] Error disabling App Nap: {e}")
else:
    print("[Disable App Nap] Not running on macOS, skipping")
