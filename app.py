from flask import Flask, render_template, request
import random

app = Flask(__name__)

# --- 1. 完整的 78 张塔罗牌数据 ---
major_arcana = [
    "愚人 (The Fool)", "魔术师 (The Magician)", "女祭司 (The High Priestess)",
    "皇后 (The Empress)", "皇帝 (The Emperor)", "教皇 (The Hierophant)",
    "恋人 (The Lovers)", "战车 (The Chariot)", "力量 (Strength)",
    "隐士 (The Hermit)", "命运之轮 (Wheel of Fortune)", "正义 (Justice)",
    "倒吊人 (The Hanged Man)", "死神 (Death)", "节制 (Temperance)",
    "恶魔 (The Devil)", "高塔 (The Tower)", "星星 (The Star)",
    "月亮 (The Moon)", "太阳 (The Sun)", "审判 (Judgement)", "世界 (The World)"
]
suits = ["权杖 (Wands)", "圣杯 (Cups)", "宝剑 (Swords)", "星币 (Pentacles)"]
ranks = ["王牌 (Ace)", "2", "3", "4", "5", "6", "7", "8", "9", "10", "侍从 (Page)", "骑士 (Knight)", "王后 (Queen)",
         "国王 (King)"]
minor_arcana = [f"{suit} {rank}" for suit in suits for rank in ranks]
full_tarot_deck = major_arcana + minor_arcana

positions = ["过去 (Past)", "现在 (Present)", "未来 (Future)"]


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
