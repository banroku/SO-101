# manipulate.py
import subprocess
import sys


COMMAND = [
    "lerobot-replay",
    "--robot.type=so101_follower",
    "--robot.port=COM3",
    "--robot.id=my_follower_arm",
    "--dataset.repo_id=local/test",
    "--dataset.episode=0",
]


def main() -> int:
    print("Starting manipulation (single run)...")

    try:
        result = subprocess.run(COMMAND)
    except Exception as e:
        print(f"[ERROR] Exception occurred: {e}")
        return 1

    if result.returncode != 0:
        print(f"[ERROR] lerobot-replay failed. return code = {result.returncode}")
        return result.returncode

    print("Manipulation succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())