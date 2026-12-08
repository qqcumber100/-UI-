# -*- coding: utf-8 -*-
"""
把手绘圆屏 UI 草图（source_ui.jpg，视频播放器 HUD 界面）矢量化为干净线稿图纸。
风格：白底、无填充、灰黑描边——与仓库 `gen_第12次修正.py` 图纸风格一致。
基准：viewBox 440，圆心 (220,220)，圆屏半径 R=175（与既有图纸统一）。
第 14 版：纠正第 2 版图纸——时间 10:08→11:45、电量竖条→文字 14%+，两者收进顶部胶囊内。
输出：手绘播放器图纸/14-播放器图纸.svg + .png + 14-预览.html
"""
import math, os

OUT = "/workspace/sketches/手绘播放器图纸"
os.makedirs(OUT, exist_ok=True)

W = H = 440
CX = CY = 220
R = 175
INK = "#4A4A4A"     # 灰黑描边
SOFT = "#9A9A9A"    # 淡描边（外圈辅助线）
SW = 2.0


def pt(r, deg, cx=CX, cy=CY):
    t = math.radians(deg)
    return cx + r * math.cos(t), cy + r * math.sin(t)


def circle(cx, cy, r, stroke=INK, sw=SW, fill="none"):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def ellipse(cx, cy, rx, ry, stroke=INK, sw=SW):
    return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'fill="none" stroke="{stroke}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, stroke=INK, sw=SW):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>')


def text(x, y, s, size=16, fill=INK, anchor="middle", weight="400"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>')


def arrow_left(x, y, s=1.0):
    """向左箭头"""
    L = 18 * s
    part = line(x + L * 0.5, y, x - L * 0.5, y)
    part += line(x - L * 0.5, y, x - L * 0.2, y - L * 0.3)
    part += line(x - L * 0.5, y, x - L * 0.2, y + L * 0.3)
    return part


def arc_cap(cx, cy, r_mid, thickness, a1, a2, stroke=INK, sw=SW):
    """圆角弧形胶囊（无填充，描边），采样法保证端帽圆润。"""
    w = thickness
    ro, ri = r_mid + w / 2, r_mid - w / 2
    pts = []
    a = a1
    while a < a2:
        pts.append(pt(ro, a, cx, cy)); a += 2
    pts.append(pt(ro, a2, cx, cy))
    u = (math.cos(math.radians(a2)), math.sin(math.radians(a2)))
    t = (-math.sin(math.radians(a2)), math.cos(math.radians(a2)))
    c = pt(r_mid, a2, cx, cy)
    for k in range(1, 13):
        th = math.pi * k / 12
        pts.append((c[0] + (w / 2) * (math.cos(th) * u[0] + math.sin(th) * t[0]),
                    c[1] + (w / 2) * (math.cos(th) * u[1] + math.sin(th) * t[1])))
    a = a2
    while a > a1:
        pts.append(pt(ri, a, cx, cy)); a -= 2
    pts.append(pt(ri, a1, cx, cy))
    u1 = (math.cos(math.radians(a1)), math.sin(math.radians(a1)))
    t1 = (-math.sin(math.radians(a1)), math.cos(math.radians(a1)))
    c1 = pt(r_mid, a1, cx, cy)
    for k in range(1, 13):
        th = math.pi + math.pi * k / 12
        pts.append((c1[0] + (w / 2) * (math.cos(th) * u1[0] + math.sin(th) * t1[0]),
                    c1[1] + (w / 2) * (math.cos(th) * u1[1] + math.sin(th) * t1[1])))
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'


# ---------- 图标（局部坐标，居中于 0,0，随按钮一起平移/旋转） ----------
def ico_play():
    return line(-8, -11, 10, 0) + line(10, 0, -8, 11) + line(-8, 11, -8, -11)


def ico_music():
    o = circle(-4, 9, 4, sw=1.8) + circle(10, 5, 4, sw=1.8)
    o += line(-1, 9, -1, -10) + line(13, 5, 13, -13)
    o += line(-1, -10, 13, -13)
    return o


def ico_undo():
    """回转/返回箭头（近似手绘的方折箭头）"""
    o = line(-10, 6, -10, -4) + line(-10, -4, 4, -4)
    o += line(4, -4, 4, 2) + line(-10, -4, -6, -8) + line(-10, -4, -6, 0)
    return o


def ico_pin():
    """定位/分享（倒三角 + 下垂点）"""
    o = line(-11, -8, 11, -8) + line(-11, -8, 0, 6) + line(11, -8, 0, 6)
    o += line(0, 6, 0, 12) + circle(0, 13, 1.6, sw=1.4)
    return o


def ico_cc():
    return text(0, 6, "CC", 17)


def ico_plus():
    return line(-9, 0, 9, 0, sw=2.6) + line(0, -9, 0, 9, sw=2.6)


def ico_menu():
    o = ""
    for dy in (-7, 0, 7):
        o += line(-11, dy, 11, dy, sw=2.2)
    return o


def ico_star():
    """收藏：五角星线稿"""
    pts = []
    for i in range(5):
        ang = -math.pi / 2 + i * 2 * math.pi / 5
        pts.append((10 * math.cos(ang), 10 * math.sin(ang)))
    o = ""
    for i in range(5):
        a, b = pts[i], pts[(i + 2) % 5]
        o += line(a[0], a[1], b[0], b[1], sw=1.8)
    return o


def ico_clock():
    """稍后再看：圆 + 时针分针"""
    o = circle(0, 0, 9, sw=1.8)
    o += line(0, 0, 0, -6, sw=1.8) + line(0, 0, 4, 2, sw=1.8)
    return o


def ico_history():
    """历史：回退箭头（弧 + 箭头），略上移以便被'更多'压住时仍可辨"""
    o = ('<path d="M -9 -1 A 9 9 0 1 1 -2 6" fill="none" '
         f'stroke="{INK}" stroke-width="1.8"/>')
    o += line(-9, -1, -9, -8, sw=1.8) + line(-9, -1, -2, -1, sw=1.8)
    return o


def ico_lock(x, y):
    """锁头：矩形 + 上方半圆钩 + 中心箭头"""
    o = f'<rect x="{x-11:.1f}" y="{y-2:.1f}" width="22" height="18" rx="3" fill="none" stroke="{INK}" stroke-width="{SW}"/>'
    o += f'<path d="M {x-7:.1f} {y-2:.1f} A 7 7 0 0 1 {x+7:.1f} {y-2:.1f}" fill="none" stroke="{INK}" stroke-width="{SW}"/>'
    # 中心向上的箭头（线条绘制，避免字体缺字方框）
    o += line(x, y + 14, x, y + 4, sw=1.8)
    o += line(x, y + 4, x - 3, y + 7, sw=1.8) + line(x, y + 4, x + 3, y + 7, sw=1.8)
    return o


def group(cx, cy, body, rot=0):
    tr = f'translate({cx:.1f},{cy:.1f})'
    if rot:
        tr += f' rotate({rot})'
    return f'<g transform="{tr}">{body}</g>'


def build():
    b = ['<rect width="100%" height="100%" fill="#FFFFFF"/>']
    # 1) 圆屏边界：外圈淡 + 内圈深（手绘双圈）
    b.append(circle(CX, CY, R, stroke=SOFT, sw=1.6))
    b.append(circle(CX, CY, R - 8, stroke=INK, sw=3.0))

    # 统一：所有按钮落在同一轨道 ORBIT，半径 BTN_R —— 到内圈边缘距离完全相同
    ORBIT = R - 40        # 135（比上一版更贴近边缘）
    BTN_R = 24            # 与下方按钮一致；外缘 159，距内圈(167)统一为 8

    # 2) 顶部时间胶囊：上下高度降低（厚度 46→38，加弓高后≈下方按钮直径 48）
    b.append(arc_cap(CX, CY, ORBIT, 38, -116, -64))
    # 时间：胶囊内偏左，电量：胶囊内偏右
    b.append(text(CX - 16, CY - ORBIT + 6, "11:45", 17))
    b.append(text(CX + 46, CY - ORBIT + 5, "14%+", 12))

    # 3) 顶部胶囊左右圆钮：与下方按钮同轨道同大小
    lx, ly = pt(ORBIT, -142)
    b.append(circle(lx, ly, BTN_R))
    b.append(group(lx, ly, arrow_left(0, 0)))
    rx, ry = pt(ORBIT, -38)
    b.append(circle(rx, ry, BTN_R))
    b.append(group(rx, ry, ico_plus()))   # 右上角改为加号

    # 4) 下方五个圆形按钮：×1 / 减 / 暂停 / 加 / 菜单
    #    两边 142°/38° 与顶部 -142°/-38° 关于水平直径严格对称；五键 26° 等分
    angles = [142, 116, 90, 64, 38]
    for ang in angles:
        x, y = pt(ORBIT, ang)
        b.append(circle(x, y, BTN_R))
    # 左下 142°：改为加号
    x, y = pt(ORBIT, 142); b.append(group(x, y, ico_plus()))
    # 减
    x, y = pt(ORBIT, 116); b.append(line(x - 10, y, x + 10, y, sw=2.6))
    # 暂停（双圈强调）
    x, y = pt(ORBIT, 90)
    b.append(circle(x, y, 18, stroke=SOFT, sw=1.4))
    b.append(line(x - 5, y - 9, x - 5, y + 9, sw=3))
    b.append(line(x + 5, y - 9, x + 5, y + 9, sw=3))
    # 加
    x, y = pt(ORBIT, 64)
    b.append(line(x - 10, y, x + 10, y, sw=2.6))
    b.append(line(x, y - 10, x, y + 10, sw=2.6))
    # 菜单（三横线）
    x, y = pt(ORBIT, 38); b.append(group(x, y, ico_menu()))

    # 5) 左侧中间：锁定图标（无圆形底，直接画锁头）
    bx, by = pt(ORBIT, 180)
    b.append(ico_lock(bx, by))

    # 5b) 右下"更多"按钮展开态：弓形胶囊两端与加号(-38°)/更多(38°)按钮边缘重合
    #     胶囊厚度=按钮直径(48)，端帽半径=24，端帽圆心正落在两按钮圆心上 → 边缘完全重合
    b.append(arc_cap(CX, CY, ORBIT, BTN_R * 2, -38, 38, stroke=SOFT, sw=1.6))
    #     五个按钮同大小，间距放大到 21°（按钮之间留一点细缝）：加号/收藏/稍后再看/历史/更多
    #     从 -38° 加号往上排，最下方历史与更多间距不足会重叠——更多按钮最后画，压在历史之上
    #     先画圆（白填充盖住穿过的胶囊线），再统一画图标，保证图标在最上层清晰可辨
    chain = [(-38, ico_plus()), (-17, ico_star()), (4, ico_clock()),
             (25, ico_history()), (38, ico_menu())]
    for ang, _ in chain:
        xx, yy = pt(ORBIT, ang)
        b.append(circle(xx, yy, BTN_R, fill="#FFFFFF"))
    for ang, ico in chain:
        xx, yy = pt(ORBIT, ang)
        b.append(group(xx, yy, ico))

    # 6) 进度条上移并加长：横线（已播放段加深）+ 滑块圆点
    bar_y = CY + 50                  # y=270（比上一版上移 18）
    bar_half = 78                    # 加长：半宽 58→78
    b.append(line(CX - bar_half, bar_y, CX + bar_half, bar_y, stroke=SOFT, sw=2.6))
    b.append(line(CX - bar_half, bar_y, CX + 18, bar_y, sw=3.4))
    b.append(circle(CX + 18, bar_y, 4.5))

    # 7) 数值移到进度条下方：上=进度时间码，下=观看人数
    b.append(text(CX, CY + 74, "11:45:14/11:45:14", 12))   # y=294 进度
    ex, ey = CX, CY + 94                                    # y=314 人数（整体居中）
    b.append(ellipse(ex - 22, ey, 9, 5, sw=1.5))
    b.append(circle(ex - 22, ey, 2, sw=1.2))
    b.append(text(ex + 19, ey + 4, "114", 13))

    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 440" '
            'width="440" height="440">' + "".join(b) + "</svg>")


svg = build()
svg_path = os.path.join(OUT, "14-播放器图纸.svg")
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(svg)
print("saved", svg_path)

try:
    import cairosvg
    png_path = os.path.join(OUT, "14-播放器图纸.png")
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=png_path, output_width=880, output_height=880)
    print("saved", png_path)
except Exception as e:
    print("PNG 导出失败:", e)

html = ("<!doctype html><html lang='zh'><head><meta charset='utf-8'>"
        "<title>播放器草图 · 线稿图纸</title><style>body{margin:0;background:#eee;"
        "display:flex;flex-direction:column;align-items:center;font-family:sans-serif;padding:24px}"
        "img{width:min(88vw,660px);box-shadow:0 4px 20px #0002}h2{color:#444}</style></head><body>"
        "<h2>手绘播放器草图 · 线稿图纸（14-播放器图纸）</h2>"
        "<img src='14-播放器图纸.svg' alt='图纸'></body></html>")
with open(os.path.join(OUT, "14-预览.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("saved 14-预览.html")
