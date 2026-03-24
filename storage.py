import json
import os
from datetime import datetime, timedelta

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
    """添加训练记录（包括休息日）"""
    data = load_data()
    data["workout"].append({
        "date": datetime.now().strftime("%Y-%m-%d"),
        **workout
    })
    save_data(data)


def add_rest_day():
    """记录休息日"""
    save_workout({
        "type": "休息",
        "duration": 0,
        "intensity": "无"
    })
    print("已记录休息日，好好恢复！")


def get_yesterday_workout():
    """获取昨天的训练记录"""
    data = load_data()
    if not data["workouts"]:
        return None
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    # 查找昨天的记录
    for workout in reversed(data['workouts']):
        if workout["date"] == yesterday:
            return workout

    return None


def get_last_workout():
    """获取最近一次训练（忽略休息日）"""
    data = load_data()
    if not data["workouts"]:
        return None

    # 从最新到最旧找第一个不是休息的记录
    for workout in reversed(data["workouts"]):
        if workout.get("type") != "休息":
            return workout

    return None
