import subprocess


def run_train(hf_user: str, device: str = "cpu"):
    cmd = [
        "lerobot-train",
        f"--dataset.repo_id={hf_user}/SO-101",
        "--policy.type=act",
        "--output_dir=outputs/train/act_SO-101",
        "--job_name=act_SO-101",
        f"--policy.device={device}",
        "--wandb.enable=true",
        f"--policy.repo_id={hf_user}/my_policy",
        "--steps=10000",
    ]
    subprocess.run(cmd)


run_train("banroku", device="cpu")
