from flask import Flask, render_template, request
import random

app = Flask(__name__)

# --- 1. 完整的 78 张塔罗牌数据 ---
major_arcana = [
    "愚  人", "魔  术  师", "女  祭  司",
    "皇  后", "皇  帝", "教  皇",
    "恋  人", "战  车", "力  量",
    "隐  士", "命  运  之  轮", "正  义",
    "倒  吊  人", "死  神", "节  制",
    "恶  魔", "高  塔", "星  星",
    "月  亮", "太  阳", "审  判", "世  界"
]
suits = ["权  杖", "圣  杯", "宝  剑", "星  币"]
ranks = ["王  牌", "二", "三", "四", "五", "六", "七", "八", "九", "十", "侍  从", "骑  士", "王  后",
         "国  王"]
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
