from lerobot.policies import load_policy
import cv2

policy = load_policy(
    "outputs/train/act_SO-101_v2/checkpoints/last",
    device="cpu"
)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # obs
    obs = {
        "front": frame   #
    }

    action = policy(obs)

    print(action) 
