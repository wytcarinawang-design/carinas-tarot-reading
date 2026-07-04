from flask import Flask, render_template, request
import random

app = Flask(__name__)

# --- 1. 完整的 78 张塔罗牌数据 ---
major_arcana = [
    "愚人", "魔术师", "女祭司",
    "皇后", "皇帝", "教皇",
    "恋人", "战车", "力量",
    "隐士", "命运之轮", "正义",
    "倒吊人", "死神", "节制",
    "恶魔", "高塔", "星星",
    "月亮", "太阳", "审判", "世界"
]
suits = ["权杖", "圣杯", "宝剑", "星币"]
ranks = ["王牌", "二", "三", "四", "五", "六", "七", "八", "九", "十", "侍从", "骑士", "王后",
         "国王"]
minor_arcana = [f"{suit} {rank}" for suit in suits for rank in ranks]
full_tarot_deck = major_arcana + minor_arcana

positions = ["过去", "现在", "未来"]


# --- 2. 网页路由配置 ---
@app.route('/')
def index():
    # 首页：展示占卜按钮
    return render_template('index.html', result=None)


@app.route('/draw', methods=['POST'])
def draw():
    # 抽牌逻辑
    drawn_cards = random.sample(full_tarot_deck, 3)
    results = []

    for i in range(3):
        orientation = random.choice(["正位", "逆位"])
        results.append({
            "position": positions[i],
            "card": drawn_cards[i],
            "orientation": orientation
        })

    # 将结果渲染到前端页面
    return render_template('index.html', result=results)


if __name__ == '__main__':
    app.run(debug=True)
