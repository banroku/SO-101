# trigger_key.py
import sys


def main() -> int:
    print("Press Enter to trigger...")

    try:
        input()  # Enter待ち（ブロッキング）
    except KeyboardInterrupt:
        print("Cancelled by user.")
        return 1

    print("Trigger detected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())