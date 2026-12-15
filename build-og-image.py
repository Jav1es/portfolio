#!/usr/bin/env python3
"""生成社交分享图 og-image.jpg（1200x630）——甲方科技项目管理定位。"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
FONT = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"

def f(size):
    return ImageFont.truetype(FONT, size, index=0)

img = Image.new("RGB", (W, H), "#0b1220")
d = ImageDraw.Draw(img)

# 背景：右侧斜向色块
d.polygon([(760, 0), (1200, 0), (1200, 630), (930, 630)], fill="#101b30")
d.polygon([(1040, 0), (1200, 0), (1200, 300)], fill="#14284a")
d.rectangle([0, 0, 8, H], fill="#2563eb")

# 顶部标签
d.text((72, 58), "个人作品集 · 2026", font=f(22), fill="#7dd3fc")

# 姓名与定位
d.text((72, 106), "黄家辉", font=f(82), fill="#ffffff")
d.text((72, 214), "政府科技项目管理 / 科技项目申报经理", font=f(35), fill="#bfdbfe")
d.text((72, 276), "2021.04–2026.11 · 服务 100+ 企业 · 200+ 项目通过", font=f(25), fill="#9fb0c7")

# 指标卡
cards = [
    ("200+", "项目通过"),
    ("100+", "服务企业"),
    ("24 家", "单年高企认定最高通过"),
]
x = 72
for i, (num, label) in enumerate(cards):
    w = 328 if i < 2 else 352
    d.rounded_rectangle([x, 358, x + w, 492], radius=14, fill="#0f1a2e", outline="#2b4162", width=2)
    d.text((x + 22, 378), num, font=f(46), fill="#ffffff")
    d.text((x + 22, 442), label, font=f(22), fill="#9fb0c7")
    x += w + 16

# 底部
d.text((72, 540), "求职意向：甲方科技项目管理（主管 / 经理）", font=f(26), fill="#e2e8f0")
d.text((72, 586), "jav1es.github.io/portfolio", font=f(21), fill="#7dd3fc")

img.save("og-image.jpg", quality=92, optimize=True)
print("wrote og-image.jpg")
