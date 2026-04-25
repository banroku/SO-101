# trigger_camera.py
import sys
import time
from pathlib import Path

import cv2
import numpy as np

from camera_profiles import PROFILES


PROFILE_NAME = "default"


def get_backend(backend_name: str | None):
    if not backend_name:
        return None
    return getattr(cv2, backend_name, None)


def open_camera(camera_index: int, backend_name: str | None):
    backend = get_backend(backend_name)

    if backend is not None:
        cap = cv2.VideoCapture(camera_index, backend)
        if cap.isOpened():
            return cap

    cap = cv2.VideoCapture(camera_index)
    if cap.isOpened():
        return cap

    return None


def crop_roi(img, roi):
    if roi is None:
        return img
    x, y, w, h = roi
    return img[y:y+h, x:x+w]


def load_background(path: str):
    bg = cv2.imread(path)
    if bg is None:
        raise FileNotFoundError(f"background image not found: {path}")
    return bg


# def count_changed_pixels(frame_roi, bg_roi, diff_threshold: int) -> tuple[int, np.ndarray]:
#     diff = cv2.absdiff(frame_roi, bg_roi)
#     gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
#     _, binary = cv2.threshold(gray, diff_threshold, 255, cv2.THRESH_BINARY)
#     changed_pixels = int(np.count_nonzero(binary))
#     return changed_pixels, binary

def count_changed_pixels(frame_roi, bg_roi, diff_threshold: int):
    diff = cv2.absdiff(frame_roi, bg_roi)
    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, diff_threshold, 255, cv2.THRESH_BINARY)
    changed_pixels = int(np.count_nonzero(binary))

    overlay = frame_roi.copy()
    overlay[binary > 0] = (0, 0, 255)  # 赤

    return changed_pixels, binary, overlay


def template_match(frame_roi, template_path: str) -> float:
    template = cv2.imread(template_path)
    if template is None:
        raise FileNotFoundError(f"template image not found: {template_path}")

    if template.shape[0] > frame_roi.shape[0] or template.shape[1] > frame_roi.shape[1]:
        raise ValueError("template image is larger than frame/roi")

    result = cv2.matchTemplate(frame_roi, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, _ = cv2.minMaxLoc(result)
    return float(max_val)


def main() -> int:
    cfg = PROFILES[PROFILE_NAME]

    camera_index = cfg["camera_index"]
    backend_name = cfg.get("backend")
    roi = cfg.get("roi")
    background_path = cfg["background_path"]
    diff_threshold = cfg["diff_threshold"]
    changed_pixels_threshold = cfg["changed_pixels_threshold"]
    poll_sec = cfg["poll_sec"]
    show_debug_window = cfg.get("show_debug_window", False)
    template_enabled = cfg.get("template_enabled", False)
    template_path = cfg.get("template_path")
    template_threshold = cfg.get("template_threshold", 0.92)

    print(f"trigger_camera start: profile={PROFILE_NAME}")
    print(f"camera_index={camera_index}, backend={backend_name}")

    try:
        bg_full = load_background(background_path)
    except Exception as e:
        print(f"[ERROR] {e}")
        return 1

    bg_roi = crop_roi(bg_full, roi)

    cap = open_camera(camera_index, backend_name)
    if cap is None:
        print("[ERROR] camera open failed")
        return 1

    print("Waiting for camera trigger... Press Ctrl+C to cancel.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("[ERROR] frame read failed")
                cap.release()
                return 1

            frame_roi = crop_roi(frame, roi)

            # 背景画像とサイズ不一致なら止める
            if frame_roi.shape != bg_roi.shape:
                print("[ERROR] frame size and background size do not match")
                print(f"frame_roi.shape={frame_roi.shape}")
                print(f"bg_roi.shape={bg_roi.shape}")
                cap.release()
                return 1

            changed_pixels, binary, overlay = count_changed_pixels(
                frame_roi,
                bg_roi,
                diff_threshold,
            )

            message = f"changed_pixels={changed_pixels}"

            triggered = False

            if changed_pixels >= changed_pixels_threshold:
                if template_enabled:
                    try:
                        score = template_match(frame_roi, template_path)
                    except Exception as e:
                        print(f"[ERROR] template match failed: {e}")
                        cap.release()
                        return 1

                    message += f", template_score={score:.3f}"

                    if score >= template_threshold:
                        triggered = True
                else:
                    triggered = True

            print(message, end="\r")

            if show_debug_window:
                #cv2.imshow("camera frame", frame_roi)
                cv2.imshow("diff overlay", overlay)
                # cv2.imshow("background diff", binary)

                # qで手動終了
                key = cv2.waitKey(1) & 0xFF
                if key == ord("q"):
                    print("\nCancelled by user.")
                    cap.release()
                    cv2.destroyAllWindows()
                    return 1

            if triggered:
                print()
                print("Trigger detected.")
                cap.release()
                if show_debug_window:
                    cv2.destroyAllWindows()
                return 0

            time.sleep(poll_sec)

    except KeyboardInterrupt:
        print("\nCancelled by user.")
        cap.release()
        if show_debug_window:
            cv2.destroyAllWindows()
        return 1


if __name__ == "__main__":
    sys.exit(main())