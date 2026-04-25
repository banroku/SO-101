# camera_monitor.py
import sys
import cv2

from camera_profiles import PROFILES


PROFILE_NAME = "default"


def get_backend(backend_name):
    if not backend_name:
        return None
    return getattr(cv2, backend_name, None)


def open_camera(camera_index, backend_name):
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


def load_background(path):
    bg = cv2.imread(path)
    if bg is None:
        raise FileNotFoundError(f"background image not found: {path}")
    return bg


def make_overlay(frame_roi, bg_roi, diff_threshold):
    diff = cv2.absdiff(frame_roi, bg_roi)
    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, diff_threshold, 255, cv2.THRESH_BINARY)

    overlay = frame_roi.copy()
    overlay[binary > 0] = (0, 0, 255)  # BGRで赤

    changed_pixels = int((binary > 0).sum())
    return overlay, changed_pixels


def main():
    cfg = PROFILES[PROFILE_NAME]

    camera_index = cfg["camera_index"]
    backend_name = cfg.get("backend")
    roi = cfg.get("roi")
    background_path = cfg["background_path"]
    diff_threshold = cfg["diff_threshold"]

    print(f"camera_monitor start: profile={PROFILE_NAME}")
    print("Press q to quit.")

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

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] frame read failed")
            cap.release()
            cv2.destroyAllWindows()
            return 1

        frame_roi = crop_roi(frame, roi)

        if frame_roi.shape != bg_roi.shape:
            print("[ERROR] frame size and background size do not match")
            print(f"frame_roi.shape={frame_roi.shape}")
            print(f"bg_roi.shape={bg_roi.shape}")
            cap.release()
            cv2.destroyAllWindows()
            return 1

        overlay, changed_pixels = make_overlay(frame_roi, bg_roi, diff_threshold)

        cv2.putText(
            overlay,
            f"changed_pixels={changed_pixels}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.0,
            (0, 255, 0),
            2,
            cv2.LINE_AA,
        )

        cv2.imshow("camera monitor", overlay)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("camera_monitor finished.")
    return 0


if __name__ == "__main__":
    sys.exit(main())