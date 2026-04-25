# main.py
import subprocess
import sys
import time
import msvcrt


#TRIGGER_SCRIPT = "trigger_key.py"
TRIGGER_SCRIPT = "trigger_camera.py"
#MANIPULATE_SCRIPT = "manipulate.py"
MANIPULATE_SCRIPT = "manipulate_dummy.py"


def run_python_script(script_name: str) -> int:
    try:
        result = subprocess.run([sys.executable, script_name])
        return result.returncode
    except Exception as e:
        print(f"[ERROR] Failed to run {script_name}: {e}")
        return 1


def wait_with_cancel(timeout_sec: int = 5) -> bool:
    """
    timeout中にYが押されたらTrue（=終了）
    押されなければFalse（=続行）
    """
    print(f"Type Y within {timeout_sec} seconds to stop...")

    start = time.time()

    while time.time() - start < timeout_sec:
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            if key.lower() == "y":
                return True
            return False
        time.sleep(0.1)

    return False


def main() -> int:
    print("=== Sequence control start ===")

    cycle = 1

    while True:
        print()
        print(f"--- Cycle {cycle} ---")

        print("Waiting for keyboard trigger...")
        trigger_rc = run_python_script(TRIGGER_SCRIPT)
        if trigger_rc != 0:
            print(f"[ERROR] Trigger failed. return code = {trigger_rc}")
            return trigger_rc

        print("Trigger received.")
        print("Running robot manipulation...")

        manipulate_rc = run_python_script(MANIPULATE_SCRIPT)
        if manipulate_rc != 0:
            print(f"[ERROR] Manipulation failed. return code = {manipulate_rc}")
            return manipulate_rc

        print("Manipulation completed.")

        # 次ループ前の5秒待機
        stop = wait_with_cancel(5)
        if stop:
            print("User requested stop.")
            break

        cycle += 1

    print()
    print("=== Sequence control finished ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())