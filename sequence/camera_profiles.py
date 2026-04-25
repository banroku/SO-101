# camera_profiles.py

PROFILES = {
    "default": {
        "camera_index": 1,
        "backend": "CAP_DSHOW",
        "roi": None,

        "background_path": "patterns/background_default.png",

        # 背景差分
        "diff_threshold": 40,
        "changed_pixels_threshold": 30000,

        # 監視間隔
        "poll_sec": 0.3,

        # デバッグ表示
        "show_debug_window": True,

        # 将来拡張用
        "template_enabled": False,
        "template_path": "patterns/template_default.png",
        "template_threshold": 0.92,
    },
}