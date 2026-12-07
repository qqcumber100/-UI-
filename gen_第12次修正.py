# -*- coding: utf-8 -*-
"""把 nothing 仓库手绘草图矢量化为描边风格 SVG（白底、无填充、灰黑线条）。"""
import math, os

OUT = "/workspace/sketches"
os.makedirs(OUT, exist_ok=True)

# 网页预览文件命名规则：每次修正后改为「序号_修改内容摘要.html」
# 当前：第 12 次修正 —— 快捷按钮放大+胶囊六分之一圆+空隙均匀、三格式刷新菜单回顶、轮盘扇叶取消键加大
PREVIEW = "12_快捷六分弧_三格回顶_取消键加大.html"

INK = "#4a4a4a"      # 主线条
LIGHT = "#7a7a7a"    # 次线条
SW = 2.6             # 线宽

def header(title, w=440, h=440):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<rect width="100%" height="100%" fill="#ffffff"/>'
            f'<title>{title}</title>'
            f'<g fill="none" stroke="{INK}" stroke-width="{SW}" '
            f'stroke-linecap="round" stroke-linejoin="round">')

FOOT = '</g></svg>'

def save(name, body, title, w=440, h=440):
    svg = header(title, w, h) + body + FOOT
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("saved", name)

def circle(cx, cy, r, stroke=INK, sw=SW):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" stroke="{stroke}" stroke-width="{sw}"/>'

def line(x1,y1,x2,y2, stroke=INK, sw=SW):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')

def text(x, y, s, size=18, anchor="middle", stroke=INK):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="Noto Sans CJK SC, sans-serif" font-size="{size}" '
            f'fill="{stroke}" stroke="none" text-anchor="{anchor}">{s}</text>')

# ---- 图标：以 (0,0) 为中心、10x10 左右的描边图形 ----
def ico_person():
    return (circle(0,-3,3,LIGHT,2) +
            '<path d="M -6 6 Q 0 0 6 6" stroke="'+LIGHT+'" stroke-width="2" fill="none"/>')

def ico_home():
    return (f'<path d="M -7 -1 L 0 -7 L 7 -1" stroke="{LIGHT}" stroke-width="2" fill="none"/>'
            f'<path d="M -5 -2 L -5 6 L 5 6 L 5 -2" stroke="{LIGHT}" stroke-width="2" fill="none"/>'
            f'<path d="M -1.5 6 L -1.5 1 L 1.5 1 L 1.5 6" stroke="{LIGHT}" stroke-width="2" fill="none"/>')

def ico_search():
    return (circle(-2,-2,5,LIGHT,2) + line(2,2,7,7,LIGHT,2.4))

def ico_gear():
    return (circle(0,0,3,LIGHT,2) +
            f'<path d="M 0 -8 L 0 -5 M 0 8 L 0 5 M -8 0 L -5 0 M 8 0 L 5 0 '
            f'M -6 -6 L -4 -4 M 6 6 L 4 4 M -6 6 L -4 4 M 6 -6 L 4 -4" '
            f'stroke="{LIGHT}" stroke-width="2" fill="none"/>')

def ico_download():
    return (line(0,-7,0,3,LIGHT,2.2) +
            f'<path d="M -4 -1 L 0 3 L 4 -1" stroke="{LIGHT}" stroke-width="2.2" fill="none"/>'
            f'<path d="M -7 6 L 7 6" stroke="{LIGHT}" stroke-width="2.2" fill="none"/>')

def ico_more():
    return "".join(circle(x,y,1.3,LIGHT,1.6) for x in (-4,0,4) for y in (-4,0,4))

def ico_login():
    return (f'<path d="M -2 -7 L -6 -7 L -6 7 L -2 7" stroke="{LIGHT}" stroke-width="2" fill="none"/>'
            + line(-3,0,6,0,LIGHT,2.2) +
            f'<path d="M 3 -3 L 6 0 L 3 3" stroke="{LIGHT}" stroke-width="2.2" fill="none"/>')

def ico_chat():
    return (f'<path d="M -7 -5 L 7 -5 L 7 3 L -2 3 L -6 7 L -6 3 L -7 3 Z" '
            f'stroke="{LIGHT}" stroke-width="2" fill="none"/>'
            + "".join(circle(x,0,0.9,LIGHT,1.4) for x in (-3,0,3)))

def ico_down_arrow():
    return (line(0,-7,0,5,LIGHT,2.2) +
            f'<path d="M -4 1 L 0 5 L 4 1" stroke="{LIGHT}" stroke-width="2.2" fill="none"/>')

def ico_up_arrow():
    return (line(0,7,0,-5,LIGHT,2.2) +
            f'<path d="M -4 -1 L 0 -5 L 4 -1" stroke="{LIGHT}" stroke-width="2.2" fill="none"/>')

def ico_star():
    pts=[]
    for i in range(10):
        a = math.radians(-90 + i*36)
        r = 7 if i%2==0 else 3
        pts.append(f"{r*math.cos(a):.1f},{r*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" stroke="{LIGHT}" stroke-width="1.8" fill="none"/>'

def ico_play():
    return f'<path d="M -4 -6 L 7 0 L -4 6 Z" stroke="{LIGHT}" stroke-width="2" fill="none"/>'

def ico_clock():
    return (circle(0,0,7,LIGHT,2) + line(0,0,0,-4,LIGHT,2) + line(0,0,4,2,LIGHT,2))

def ico_power():
    return (f'<path d="M -6 -4 A 7 7 0 1 0 6 -4" stroke="{LIGHT}" stroke-width="2" fill="none"/>'
            + line(0,-8,0,0,LIGHT,2.2))

def ico_menu():
    return "".join(line(-5,y,5,y,LIGHT,2) for y in (-4,0,4))

def ico_refresh():
    return (f'<path d="M -7 -2 A 7 7 0 1 1 -5 5" stroke="{LIGHT}" stroke-width="2" fill="none"/>'
            f'<path d="M -7 -7 L -7 -2 L -2 -2" stroke="{LIGHT}" stroke-width="2" fill="none"/>')

def ico_plus():
    return line(-6,0,6,0,LIGHT,2.4) + line(0,-6,0,6,LIGHT,2.4)

def ico_x():
    return line(-6,-6,6,6,LIGHT,3) + line(-6,6,6,-6,LIGHT,3)

def ico_check():
    return f'<path d="M -6 0 L -1 5 L 7 -5" stroke="{LIGHT}" stroke-width="3" fill="none"/>'

def ico_smile():
    return (circle(0,0,7,LIGHT,2) +
            "".join(circle(x,-2,0.9,LIGHT,1.4) for x in (-2.5,2.5)) +
            f'<path d="M -4 2 Q 0 6 4 2" stroke="{LIGHT}" stroke-width="2" fill="none"/>')

def ico_wave():
    return f'<path d="M -7 2 Q -4 -5 -1 2 T 7 2" stroke="{LIGHT}" stroke-width="2" fill="none"/>'

def ico_image():
    """图片/相册：矩形框 + 太阳 + 山峰"""
    return (f'<rect x="-8" y="-6" width="16" height="12" stroke="{LIGHT}" stroke-width="2" fill="none"/>'
            + circle(-4,-2.5,1.2,LIGHT,1.4)
            + f'<path d="M -7 5 L -1.5 -1 L 3 4 L 5.5 1.5 L 8 5" stroke="{LIGHT}" stroke-width="1.8" fill="none"/>')

def ico_return():
    """换行/回车箭头 ↵"""
    return (f'<path d="M 5 -7 L 5 2 L -3 2" stroke="{LIGHT}" stroke-width="2" fill="none"/>'
            + f'<path d="M 0.5 -2.5 L -4 2 L 0.5 6.5" stroke="{LIGHT}" stroke-width="2" fill="none"/>')

ICON_SCALE = 1.15   # 所有图标内部图形统一适当放大

def place(ico, cx, cy, scale=1.0, rot=0):
    r = f' rotate({rot:.1f})' if rot else ''
    s = scale * ICON_SCALE
    return f'<g transform="translate({cx:.1f},{cy:.1f}){r} scale({s:.2f})">{ico()}</g>'

# ---- 弧形工具：角度以时钟方向，0=正右，90=正下，180=正左，270=正上 ----
def arc_band(cx, cy, r_out, r_in, a1, a2, stroke=INK, sw=SW):
    """圆环扇形（贴合圆周的弧形带）：从 a1 到 a2 度"""
    def pt(r,a):
        t=math.radians(a); return (cx+r*math.cos(t), cy+r*math.sin(t))
    x1,y1=pt(r_out,a1); x2,y2=pt(r_out,a2)
    x3,y3=pt(r_in,a2);  x4,y4=pt(r_in,a1)
    large = 1 if (a2-a1)>180 else 0
    d=(f'M {x1:.1f} {y1:.1f} A {r_out:.1f} {r_out:.1f} 0 {large} 1 {x2:.1f} {y2:.1f} '
       f'L {x3:.1f} {y3:.1f} A {r_in:.1f} {r_in:.1f} 0 {large} 0 {x4:.1f} {y4:.1f} Z')
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="none"/>'

def arc_center(cx, cy, r, deg):
    t=math.radians(deg); return (cx+r*math.cos(t), cy+r*math.sin(t))

def arc_cap(cx, cy, r_mid, thickness, a1, a2, stroke=INK):
    """空心的圆角弧形胶囊：外弧 + 两端半圆 + 内弧，描边不填充"""
    w=thickness; ro=r_mid+w/2; ri=r_mid-w/2
    pts=[]
    # 外弧 a1 -> a2
    a=a1
    while a<a2:
        pts.append(arc_center(cx,cy,ro,a)); a+=2
    pts.append(arc_center(cx,cy,ro,a2))
    # a2 端半圆（朝弧前进方向凸出）
    u=(math.cos(math.radians(a2)),math.sin(math.radians(a2)))
    t=(-math.sin(math.radians(a2)),math.cos(math.radians(a2)))
    c=arc_center(cx,cy,r_mid,a2)
    for k in range(1,13):
        th=math.pi*k/12
        pts.append((c[0]+(w/2)*(math.cos(th)*u[0]+math.sin(th)*t[0]),
                    c[1]+(w/2)*(math.cos(th)*u[1]+math.sin(th)*t[1])))
    # 内弧 a2 -> a1
    a=a2
    while a>a1:
        pts.append(arc_center(cx,cy,ri,a)); a-=2
    pts.append(arc_center(cx,cy,ri,a1))
    # a1 端半圆（朝反方向凸出）
    u1=(math.cos(math.radians(a1)),math.sin(math.radians(a1)))
    t1=(-math.sin(math.radians(a1)),math.cos(math.radians(a1)))
    c1=arc_center(cx,cy,r_mid,a1)
    for k in range(1,13):
        th=math.pi+math.pi*k/12
        pts.append((c1[0]+(w/2)*(math.cos(th)*u1[0]+math.sin(th)*t1[0]),
                    c1[1]+(w/2)*(math.cos(th)*u1[1]+math.sin(th)*t1[1])))
    d="M "+" L ".join(f"{x:.1f} {y:.1f}" for x,y in pts)+" Z"
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{SW}" fill="none"/>'

def text_arc(cx, cy, r, a1, a2, s, size=18, stroke=INK, flip=False):
    """文字沿弧线排布。a1->a2；flip=True 时把文字倒置到弧内侧上方"""
    def pt(r,a):
        t=math.radians(a); return (cx+r*math.cos(t), cy+r*math.sin(t))
    x1,y1=pt(r,a1); x2,y2=pt(r,a2)
    sweep = 0 if a2<a1 else 1
    large = 1 if abs(a2-a1)>180 else 0
    pid = f"arc{int(cx)}{int(cy)}{int(r)}{int(a1)}{int(a2)}{'f' if flip else ''}"
    if flip:
        d=f'M {x2:.1f} {y2:.1f} A {r:.1f} {r:.1f} 0 {large} 0 {x1:.1f} {y1:.1f}'
    else:
        d=f'M {x1:.1f} {y1:.1f} A {r:.1f} {r:.1f} 0 {large} {sweep} {x2:.1f} {y2:.1f}'
    return (f'<defs><path id="{pid}" d="{d}" fill="none" stroke="none"/></defs>'
            f'<text font-family="Noto Sans CJK SC, sans-serif" font-size="{size}" fill="{stroke}" '
            f'stroke="none" text-anchor="middle">'
            f'<textPath xlink:href="#{pid}" startOffset="50%">{s}</textPath></text>')

# ============================================================
# 第二张照片
# ============================================================

# 1) 轮盘式环形菜单
def gen_wheel():
    b = ""
    cx=cy=220; R=175
    b += circle(cx,cy,R) + circle(cx,cy,R-8,LIGHT,1.6)   # 外圈双线
    # 中心取消键加大到 56
    # 8 个按钮居中于 167 与 56 之间的环（中径 111），内外间距相等
    icos = [ico_home, ico_search, ico_gear, ico_download, ico_more, ico_login, ico_chat, ico_person]
    rr = 111; br = 38
    for i,f in enumerate(icos):
        a = math.radians(-90 + i*45)
        x = cx + rr*math.cos(a); y = cy + rr*math.sin(a)
        b += circle(x,y,br) + place(f,x,y,1.25)
    b += circle(cx,cy,56) + circle(cx,cy,48,LIGHT,1.6)
    b += line(cx-27,cy-27,cx+27,cy+27,INK,3) + line(cx-27,cy+27,cx+27,cy-27,INK,3)
    save("02_wheel.svg", b, "环形菜单·轮盘式")

# 2) 扇叶式环形菜单
def gen_fan():
    b = ""; cx=cy=220; R=175; rin=56
    b += circle(cx,cy,R) + circle(cx,cy,R-8,LIGHT,1.6)
    # 8 等分扇形分隔线
    for i in range(8):
        a = math.radians(-90 + i*45 + 22.5)  # 分界在扇区之间
        x1 = cx + rin*math.cos(a); y1 = cy + rin*math.sin(a)
        x2 = cx + (R-8)*math.cos(a); y2 = cy + (R-8)*math.sin(a)
        b += line(x1,y1,x2,y2,INK,2.2)
    icos = [ico_home, ico_search, ico_gear, ico_download, ico_down_arrow, ico_login, ico_chat, ico_person]
    for i,f in enumerate(icos):
        a = math.radians(-90 + i*45)
        x = cx + 112*math.cos(a); y = cy + 112*math.sin(a)
        b += place(f,x,y,1.35)
    b += circle(cx,cy,rin) + circle(cx,cy,rin-8,LIGHT,1.6)
    b += line(cx-26,cy-26,cx+26,cy+26,INK,3) + line(cx-26,cy+26,cx+26,cy-26,INK,3)
    save("02_fan.svg", b, "环形菜单·扇叶式")

# 3) 半圆快捷入口（右下弧形三个按钮：收藏/播放/历史）
def gen_half():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    # 胶囊改为六分之一圆（60°：22°~82°），中线 R-36、厚 50（外缘距边约 11）
    b += arc_cap(cx,cy,R-36,50,22,82)
    # 按钮放大到 24；三按钮沿弧均匀分布，使按钮之间的空隙 = 按钮到胶囊两端的空隙
    rr = R-36
    data = [(32,ico_clock),(52,ico_play),(72,ico_star)]
    for deg,f in data:
        x,y = arc_center(cx,cy,rr,deg)
        b += circle(x,y,24) + place(f,x,y,1.05)
    save("02_half.svg", b, "快捷入口·弧形式")

# 4) 胶囊"网络错误"
def gen_pill():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    # 贴合底部圆周的弧形胶囊（两端上翘）
    b += arc_cap(cx,cy,R-33,42,55,125)
    b += text_arc(cx,cy,R-33,124,56,"网络错误",19)
    save("02_pill.svg", b, "即时反馈·胶囊提示")

# 5) 点阵式页面操作（上方三横 + 下排 电源/更多/上箭头）
def gen_tri():
    b = ""; cx=220; cy=200; R=175
    b += circle(cx,cy,R)
    # 上方菜单圆（恢复上一版）
    b += circle(cx,cy+62,26) + place(ico_menu,cx,cy+62,1.1)
    # 下排三个沿底部圆弧分布（恢复上一版：半径 137、按钮 26）
    for deg,f in [(122,ico_power),(90,ico_more),(58,ico_up_arrow)]:
        x,y=arc_center(cx,cy,137,deg)
        b += circle(x,y,26) + place(f,x,y,1.1)
    save("02_tri.svg", b, "页面操作·点阵式")

# 6) 底部三格弧形条（G/三横/下箭头）
def gen_quad():
    b = ""; cx=220; cy=220; R=175
    b += circle(cx,cy,R)
    # 底部弧形三格带（圆角，缩短）：角度 62°~118°，中线 R-33、厚 42
    a0,a1 = 62,118
    b += arc_cap(cx,cy,R-33,42,a0,a1)
    # 中间格更大：中间 26°、两侧各 15°（三格 15/26/15）
    mid=26; side=(a1-a0-mid)/2
    b1=a0+side; b2=b1+mid
    # 分隔线严格沿直径（径向）方向：同角度、从外缘 R-12 到内缘 R-54
    for a in (b1,b2):
        x1,y1=arc_center(cx,cy,R-12,a); x2,y2=arc_center(cx,cy,R-54,a)
        b += line(x1,y1,x2,y2,LIGHT,1.8)
    # 三个按钮放在各自格中心，中间格更宽敞
    # 屏幕从左到右：刷新 / 菜单 / 回到顶部（上箭头），图标正立不旋转
    # 角度越大越靠屏幕左：110.5°在左、90°居中、69.5°在右
    for a,f in [((b2+a1)/2,ico_refresh),((b1+b2)/2,ico_menu),((a0+b1)/2,ico_up_arrow)]:
        x,y=arc_center(cx,cy,R-33,a)
        b += place(f,x,y,0.75)
    save("02_quad.svg", b, "页面操作·三格式")

# 7) 时间带样式1（顶部弓形 10:08 + ××××）
def gen_time1():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    # 弓形边界与内接正方形上边重合（y = cy - R/√2）
    ycut = cy - R/math.sqrt(2)
    dx = math.sqrt(R*R-(cy-ycut)**2)
    b += line(cx-dx,ycut,cx+dx,ycut,INK,2.4)
    b += text(cx, ycut-30, "10:08   21%", 16)
    b += text(cx, ycut-8, "×  ×  ×  ×", 15)
    save("02_time1.svg", b, "时间带·样式一")

# 8) 时间带样式2（顶部胶囊 10:08）
def gen_time2():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    # 顶部弧形胶囊：改窄（厚 30）、更靠近边缘（R-20）
    b += arc_cap(cx,cy,R-20,30,252,288)
    # 文字沿胶囊上缘向上凸起：半径取胶囊外缘 R-20+15=R-5，flip 使字在弧上方
    b += text_arc(cx,cy,R-6,288,252,"10:08",18,flip=True)
    save("02_time2.svg", b, "时间带·样式二")

# ============================================================
# 第一张照片
# ============================================================

# 9) 时间带（顶部弓形 ×××× 0:08 3/8）
def gen_time_img1():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    ycut = 130
    dx = math.sqrt(R*R-(cy-ycut)**2)
    b += line(cx-dx,ycut,cx+dx,ycut,INK,2.4)
    b += text(cx, ycut-42, "0:08    3/8", 17)
    b += text(cx, ycut-12, "×  ×  ×  ×", 17)
    save("01_time.svg", b, "时间带（第一张照片）")

# 10) 界面示例（#示例# + 占位文字 + 底部 X/✓）
def gen_example():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    b += text(cx, 110, "# 示例 #", 22)
    b += text(cx, 160, "示例 示例 示", 18)
    b += text(cx, 200, "例 示 例 示 例", 18)
    # 底部两个分开的、贴合圆周的弧形胶囊：左 X（左下段）、右 勾（右下段）
    b += arc_cap(cx,cy,R-33,40,107,133)
    b += arc_cap(cx,cy,R-33,40,47,73)
    x1,y1=arc_center(cx,cy,R-33,120); b += place(ico_x,x1,y1,1.0)
    x2,y2=arc_center(cx,cy,R-33,60);  b += place(ico_check,x2,y2,1.0)
    save("01_example.svg", b, "界面·示例文本")

# 11) 转发弹窗（#转发# + 头像行 + 输入框 + 提示 + X/✓）
def gen_forward():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    b += text(cx, 78, "# 转发 #", 22)
    # 3 个圆形头像（删掉左边一个），左右边界与下方文本框对齐（圆心 x=138/220/302，半径28 → 边 110~330）
    xs=[138,220,302]
    for i,x in enumerate(xs):
        b += circle(x,128,28)
        if i==0: b += place(ico_check,x,128,1.0)
        elif i==2: b += place(ico_plus,x,128,1.0)
    b += text(xs[0],172,"××",13) + text(xs[1],172,"×××",13)
    b += text(xs[2],172,"更多",13)
    # 输入框
    b += (f'<rect x="110" y="190" width="220" height="50" rx="25" '
          f'stroke="{INK}" stroke-width="{SW}" fill="none"/>')
    b += text(cx,222,"说两句吧",19)
    # 提示文字
    b += text(cx,270,"卡片状态：点击授权",17)
    b += text(cx,298,"是否发送？",17)
    # 底部两个分开的、贴合圆周的弧形胶囊：左 X、右 勾
    b += arc_cap(cx,cy,R-33,40,107,133)
    b += arc_cap(cx,cy,R-33,40,47,73)
    x1,y1=arc_center(cx,cy,R-33,120); b += place(ico_x,x1,y1,1.0)
    x2,y2=arc_center(cx,cy,R-33,60);  b += place(ico_check,x2,y2,1.0)
    save("01_forward.svg", b, "界面·转发弹窗")

# 12) 私信键盘式（两排方格 + 输入文本 + 发送箭头）
def gen_dm_keyboard():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    s = R/math.sqrt(2)                 # 内接正方形半边长
    XL, XR = cx-s, cx+s                # 正方形左右边界
    yb = cy + s                        # 内接正方形下边（发送按钮直线边重合处）
    ra = R-12; d = s                   # 发送弧：与大圆同心，半径 R-12（距边 12）
    hx = math.sqrt(ra*ra - d*d)
    x1,x2 = cx-hx, cx+hx
    def rrect(x,y,w,h,r=11,sw=2.2):
        return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" '
                f'stroke="{INK}" stroke-width="{sw}" fill="none"/>')
    # 上方两排按钮：先按正方形边界画，再整体等比缩小到与发送按钮左右对齐
    upper = ""
    y1=262; h1=52; gap=12
    w1=(XR-XL-2*gap)/3
    xs=[XL, XL+w1+gap, XL+2*(w1+gap)]
    for x,f in zip(xs,[ico_image,ico_smile,ico_return]):
        upper += rrect(x,y1-h1/2,w1,h1)
        upper += place(f,x+w1/2,y1,0.9)
    y2=326; h2=50; gap2=12; wp=66
    wi=(XR-XL-gap2)-wp
    upper += rrect(XL,y2-h2/2,wi,h2)
    upper += text(XL+wi/2,y2+6,"点击输入文本",15)
    upper += rrect(XR-wp,y2-h2/2,wp,h2)
    upper += place(ico_plus,XR-wp/2,y2,0.85)
    k = hx/s                           # 等比缩放系数：使左右边界从 cx±s 缩到 cx±hx
    b += (f'<g transform="translate({cx:.1f},{cy:.1f}) scale({k:.4f}) '
          f'translate({-cx:.1f},{-cy:.1f})">{upper}</g>')
    # 底部发送按钮：同心圆弧弓形，两端用二次曲线磨圆（弧主体仍是同心圆弧、不变形）
    thl = math.atan2(d, -hx); thr = math.atan2(d, hx)
    dd = math.radians(7); c = 14
    blx,bly = cx+ra*math.cos(thl-dd), cy+ra*math.sin(thl-dd)
    brx,bry = cx+ra*math.cos(thr+dd), cy+ra*math.sin(thr+dd)
    b += (f'<path d="M {x1+c:.1f} {yb:.1f} L {x2-c:.1f} {yb:.1f} '
          f'Q {x2:.1f} {yb:.1f} {brx:.1f} {bry:.1f} '
          f'A {ra:.1f} {ra:.1f} 0 0 1 {blx:.1f} {bly:.1f} '
          f'Q {x1:.1f} {yb:.1f} {x1+c:.1f} {yb:.1f} Z" '
          f'stroke="{INK}" stroke-width="2.2" fill="none"/>')
    # 弓形内的发送箭头（向右），居中于弦与弧底之间
    ay = yb + (ra-d)*0.5
    b += (f'<path d="M {cx-26:.1f} {ay:.1f} L {cx+22:.1f} {ay:.1f} '
          f'M {cx+12:.1f} {ay-6:.1f} L {cx+22:.1f} {ay:.1f} L {cx+12:.1f} {ay+6:.1f}" '
          f'stroke="{LIGHT}" stroke-width="2.2" fill="none"/>')
    save("01_dm_keyboard.svg", b, "私信·发送页")

# 13) 私信图片式（圆内接正方形 = 原图）
def gen_dm_image():
    b = ""; cx=cy=220; R=175
    b += circle(cx,cy,R)
    s = R*0.72  # 内接正方形半边长
    b += (f'<rect x="{cx-s:.1f}" y="{cy-s:.1f}" width="{2*s:.1f}" height="{2*s:.1f}" '
          f'stroke="{INK}" stroke-width="{SW}" fill="none"/>')
    b += text(cx, cy+s+34, "（原图）", 16)
    save("01_dm_image.svg", b, "私信·原图占位")

for f in [gen_wheel,gen_fan,gen_half,gen_pill,gen_tri,gen_quad,gen_time1,gen_time2,
          gen_example,gen_forward,gen_dm_keyboard]:
    f()
print("ALL DONE")
