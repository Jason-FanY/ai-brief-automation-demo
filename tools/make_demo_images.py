"""Generate three portfolio demo images with Pillow."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples"
FONT_PATH = "C:/Windows/Fonts/msyh.ttc"

W, H = 1200, 675
BG = "#F5F7FA"
CARD = "#FFFFFF"
DARK = "#111827"
MID = "#4B5563"
ACCENT = "#2563EB"
LIGHT = "#E8EEFF"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_PATH, size)


def wrap(text: str, max_chars: int) -> list[str]:
    lines, current = [], ""
    for char in text:
        current += char
        if len(current) >= max_chars:
            lines.append(current)
            current = ""
    if current:
        lines.append(current)
    return lines


def draw_lines(draw: ImageDraw.ImageDraw, xy, lines, fnt, fill, spacing=10):
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def base(title: str, subtitle: str, badge: str):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle((40, 40, W - 40, H - 40), radius=28, fill=CARD)
    draw.rounded_rectangle((40, 40, W - 40, 148), radius=28, fill=DARK)
    draw.rectangle((40, 110, W - 40, 148), fill=DARK)
    draw.text((80, 62), title, font=font(34, True), fill="#FFFFFF")
    draw.text((80, 105), subtitle, font=font(20), fill="#C7D2FE")
    draw.rounded_rectangle((W - 310, 66, W - 80, 118), radius=18, fill=ACCENT)
    draw.text((W - 282, 78), badge, font=font(22, True), fill="#FFFFFF")
    return img, draw


def footer(draw: ImageDraw.ImageDraw, note: str):
    draw.text((80, H - 88), note, font=font(18), fill=MID)
    draw.text((80, H - 58), "github.com/Jason-FanY/ai-brief-automation-demo", font=font(18), fill=ACCENT)


def news_image():
    img, draw = base("行业周报自动化", "公开资讯 → 去重 → 关键词打分 → 摘要 → Markdown / HTML", "DEMO 01")
    draw.rounded_rectangle((80, 185, 520, 545), radius=18, fill=LIGHT)
    draw.text((110, 210), "输入", font=font(24, True), fill=ACCENT)
    draw_lines(
        draw,
        (110, 255),
        [
            "- 8 条公开资讯",
            "- 标题 / 链接 / 正文摘要",
            "- 关键词：AI、自动化、n8n",
            "- 含 1 条重复 URL",
        ],
        font(21),
        DARK,
        14,
    )
    draw.text((110, 430), "输出", font=font(24, True), fill=ACCENT)
    draw_lines(draw, (110, 470), ["- 3 条匹配简报", "- Markdown + HTML"], font(21), DARK, 12)

    draw.rounded_rectangle((560, 185, 1120, 545), radius=18, fill="#F8FAFC")
    draw.text((590, 210), "HTML 简报预览", font=font(24, True), fill=DARK)
    y = 260
    for i, title in enumerate(
        ["1. 用 n8n 把公开资讯整理成每周简报", "2. 网页采集任务的合规边界", "3. AI 内容生产中的人工复查环节"],
        1,
    ):
        draw.rounded_rectangle((590, y, 1090, y + 68), radius=12, fill="#FFFFFF", outline="#D1D5DB", width=2)
        draw.text((610, y + 18), title, font=font(18), fill=DARK)
        y += 88
    footer(draw, "示例数据，非真实客户案例；交付前保留人工复查。")
    return img


def feedback_image():
    img, draw = base("用户反馈 / issue 简报", "反馈原文 → 归并 → 关键词摘要 → 可行动点", "DEMO 02")
    draw.rounded_rectangle((80, 185, 520, 545), radius=18, fill=LIGHT)
    draw.text((110, 210), "输入", font=font(24, True), fill=ACCENT)
    draw_lines(
        draw,
        (110, 255),
        ["- 5–10 条用户反馈", "- 或 GitHub issue 列表", "- 按主题 / 关键词分类", "- 保留原始链接"],
        font(21),
        DARK,
        14,
    )
    draw.text((110, 430), "适合谁", font=font(24, True), fill=ACCENT)
    draw_lines(draw, (110, 470), ["- 独立开发者", "- 小 SaaS 团队"], font(21), DARK, 12)

    draw.rounded_rectangle((560, 185, 1120, 545), radius=18, fill="#F8FAFC")
    draw.text((590, 210), "简报条目示例", font=font(24, True), fill=DARK)
    draw.rounded_rectangle((590, 260, 1090, 380), radius=12, fill="#FFFFFF", outline="#D1D5DB", width=2)
    draw.text((610, 278), "围绕“自动化”定义一个可重复流程", font=font(20, True), fill=DARK)
    draw_lines(
        draw,
        (610, 315),
        wrap("写清输入、筛选规则和输出格式，先做 1 页样例再扩展。", 33),
        font(18),
        MID,
        6,
    )
    draw.rounded_rectangle((590, 405, 1090, 520), radius=12, fill="#FFFFFF", outline="#D1D5DB", width=2)
    draw.text((610, 423), "交付物", font=font(20, True), fill=DARK)
    draw_lines(draw, (610, 458), ["Markdown 简报 + HTML 简报 + 运行截图"], font(18), MID, 6)
    footer(draw, "示例数据，非真实客户案例；可先做 ¥199 付费小样。")
    return img


def competitor_image():
    img, draw = base("竞品 / 价格监控摘要", "公开商品页 → 采集 → AI 摘要 → 表格 / 通知", "DEMO 03")
    draw.rounded_rectangle((80, 185, 440, 545), radius=18, fill=LIGHT)
    draw.text((110, 210), "输入", font=font(24, True), fill=ACCENT)
    draw_lines(
        draw,
        (110, 255),
        ["- 竞品名称", "- 公开商品价格", "- 更新时间 / 变化说明", "- 原文链接"],
        font(21),
        DARK,
        14,
    )
    draw.text((110, 430), "边界", font=font(24, True), fill=ACCENT)
    draw_lines(draw, (110, 470), ["仅公开或授权数据", "不绕过反爬 / 登录态"], font(21), DARK, 12)

    draw.rounded_rectangle((470, 185, 1120, 545), radius=18, fill="#F8FAFC")
    draw.text((500, 210), "输出：监控表 + 摘要", font=font(24, True), fill=DARK)
    headers = ["竞品", "价格", "变化", "动作"]
    cols = [500, 700, 850, 1010]
    draw.rounded_rectangle((495, 255, 1095, 305), radius=10, fill=ACCENT)
    for x, h in zip(cols, headers):
        draw.text((x + 10, 268), h, font=font(19, True), fill="#FFFFFF")
    rows = [
        ["A 产品", "¥199", "降价 10%", "加入周报"],
        ["B 产品", "¥259", "无变化", "继续观察"],
        ["C 产品", "¥179", "新增套餐", "提醒客户"],
    ]
    y = 320
    for row in rows:
        draw.rounded_rectangle((495, y, 1095, y + 58), radius=10, fill="#FFFFFF", outline="#E5E7EB", width=2)
        for x, cell in zip(cols, row):
            draw.text((x + 10, y + 15), cell, font=font(18), fill=DARK)
        y += 70
    footer(draw, "示例数据，非真实客户案例；仅做公开或授权数据整理。")
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, maker in [
        ("demo_news_brief.png", news_image),
        ("demo_feedback_brief.png", feedback_image),
        ("demo_competitor_monitor.png", competitor_image),
    ]:
        path = OUT / name
        maker().save(path)
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
