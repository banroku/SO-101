# trigger_mouse.py
from pynput import mouse
import sys


def main() -> int:
    print("Waiting for mouse click...")

    triggered = {"flag": False}

    def on_click(x, y, button, pressed):
        if pressed:
            print(f"Mouse clicked at ({x}, {y})")
            triggered["flag"] = True
            return False  # リスナー停止

    try:
        with mouse.Listener(on_click=on_click) as listener:
            listener.join()
    except Exception as e:
        print(f"[ERROR] Mouse listener failed: {e}")
        return 1

    if triggered["flag"]:
        print("Trigger detected.")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())