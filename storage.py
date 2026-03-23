import json
import os
from datetime import datetime

PROJECT_PATH = os.path.abspath('.')
print(PROJECT_PATH)

DATA_FILE = os.path.join(PROJECT_PATH, 'data/user_data.json')


def load_data():
    """加载用户数据"""
    if not os.path.exists(DATA_FILE):
        return {"workout": [], "goal": {}}
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_data(data):
    """保存用户数据"""
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def save_workout(workout):
    """添加训练记录"""
    data = load_data()
    data["workout"].append({
        "date": datetime.now().strftime("%Y-%m-%d"),
        **workout
    })
    save_data(data)


def get_yesterday_workout():
    """获取昨天的训练记录"""
    data = load_data()
    yesterday = datetime.now().strftime("%Y-%m-%d")
    # 返回最后一条记录
    return data["workouts"][-1] if data["workouts"] else None
