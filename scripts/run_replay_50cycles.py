import subprocess
import sys
import time
import msvcrt

MAX_CYCLES = 50

COMMAND = [
    "lerobot-replay",
    "--robot.type=so101_follower",
    "--robot.port=COM3",
    "--robot.id=my_follower_arm",
    "--dataset.repo_id=local/test",
    "--dataset.episode=0",
]

success_count = 0

for i in range(1, MAX_CYCLES + 1):
    print()
    print(f"Starting cycle {i} / {MAX_CYCLES}")

    try:
        result = subprocess.run(COMMAND)
    except Exception as e:
        print(f"Exception occurred at cycle {i}: {e}")
        break

    if result.returncode != 0:
        print(f"Error occurred at cycle {i}. Stopping.")
        break

    success_count += 1
    print(f"Success count so far: {success_count}")

    if i < MAX_CYCLES:
        print("Type Y within 5 seconds if you want to finish...")

        stop = False
        start = time.time()

        while time.time() - start < 5:
            if msvcrt.kbhit():
                key = msvcrt.getwch()
                if key.lower() == "y":
                    stop = True
                break
            time.sleep(0.1)

        if stop:
            print("User requested stop.")
            break

print()
print("Finished.")
print(f"Total successful cycles: {success_count}")
sys.exit(0)
