# manipulate_dummy.py
import sys
import time


def main() -> int:
    print("NOW MOVING...")

    time.sleep(3)

    print("COMPLETE")

    return 0


if __name__ == "__main__":
    sys.exit(main())