# run_policy_once.py
import subprocess
import sys


COMMAND = [
    "lerobot-record",

    "--robot.type=so101_follower",
    "--robot.port=COM3",
    "--robot.id=my_follower_arm",

    "--robot.cameras={front: {type: opencv, index_or_path: 0, width: 640, height: 480, fps: 30}}",

    "--dataset.repo_id=banroku/eval_SO-101",
    "--dataset.single_task=SO-101 policy evaluation",

#    "--control.fps=30",
#    "--control.episode_time_s=10",
#    "--control.num_episodes=1",
#    "--control.push_to_hub=false",
#    "--control.display_data=true",

    "--dataset.fps=30",
    "--dataset.episode_time_s=30",
    "--dataset.num_episodes=1",
    "--dataset.push_to_hub=false",

    "--policy.type=act",
    "--policy.pretrained_path=outputs/train/act_SO-101/checkpoints/010000/pretrained_model",
    "--policy.device=cpu",
]


def main() -> int:
    print("Starting trained policy once...")

    try:
        result = subprocess.run(COMMAND)
    except Exception as e:
        print(f"Exception occurred: {e}")
        return 1

    if result.returncode != 0:
        print(f"Policy run failed. return code = {result.returncode}")
        return result.returncode

    print("Policy run completed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
