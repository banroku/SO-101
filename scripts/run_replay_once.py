import subprocess

COMMAND = [
    "lerobot-replay",
    "--robot.type=so101_follower",
    "--robot.port=COM3",
    "--robot.id=my_follower_arm",
    "--dataset.repo_id=local/test",
    "--dataset.episode=0",
]

result = subprocess.run(COMMAND)

if result.returncode != 0:
    print("Replay failed")
else:
    print("Replay success")
