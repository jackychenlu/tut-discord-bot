import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SETTING_PATH = os.path.join(ROOT, "setting.json")


def load_settings():
    """讀 setting.json；檔案不存在就用空的設定，不影響啟動。"""
    if not os.path.exists(SETTING_PATH):
        return {}
    with open(SETTING_PATH, mode="r", encoding="utf8") as jfile:
        return json.load(jfile)
