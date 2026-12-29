#!/usr/bin/env python3
"""生成「掌握进度-无提示加练」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

覆盖掌握看板下一步里还没独立做对的点。练习页不印提示公式或解题提示。
复用 make_day2_review_pdf.py 的字体与 ➗ 图片（assets/divide_u2797.png）。
加减乘用 ASCII：+ - x；除号用 U+2797（➗）。

依赖：reportlab
输出：Math/专项练习/掌握进度-无提示加练-打印版.pdf
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, ROOT, W, H  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

LM = 11 * mm
RM = W - LM
TITLE = "掌握进度 · 无提示当天加练"
BODY = 11.5
LEAD = 5.4 * mm
BLANK = "(     )"
CIRC = 1.15  # ○ 的宽度，按字号倍数


def text_width(s: str, size: float) -> float:
    return sum(size * CIRC if ch == "○" else base.text_width(ch, size) for ch in s)


def put(c, x: float, y: float, s: str, size: float = 14, bold: bool = False) -> float:
    """○ 画成较大的圆，其余沿用 base.put。"""
    parts = s.split("○")
    for i, part in enumerate(parts):
        if i:
            r = size * 0.48
            c.setLineWidth(0.7)
            c.circle(x + size * CIRC / 2, y + size * 0.36, r)
            c.setLineWidth(1)
            x += size * CIRC
        x = base.put(c, x, y, part, size, bold)
    return x


def wrap(s: str, size: float, width: float) -> list[str]:
    """按宽度折行，数字串和括号空不拆开。"""
    tokens = re.findall(r"\( +\)|[0-9A-Za-z○]+|\s+|.", s)
    lines, cur = [], ""
    for t in tokens:
        if cur and text_width(cur + t, size) > width:
            if t in "，。？；：、）」":
                cur += t
                continue
            lines.append(cur.rstrip())
            cur = t.lstrip()
        else:
            cur += t
    if cur:
        lines.append(cur)
    return lines


def para(c, x, y, s, width=RM - LM, size=BODY, lead=LEAD):
    for line in wrap(s, size, width):
        put(c, x, y, line, size)
        y -= lead
    return y


def section(c, y, s):
    put(c, LM, y, s, 12, bold=True)
    return y - 6.5 * mm


def footer(c, page, title):
    c.setFillGray(0.4)
    put(c, LM, 7 * mm, title, 8)
    r = f"第 {page} 页"
    put(c, RM - text_width(r, 8), 7 * mm, r, 8)
    c.setFillGray(0)


def vsub(c, x, top, label, a, b):
    """大空格竖式减法。"""
    cw, ch, carry = 8.5 * mm, 8.5 * mm, 5.5 * mm
    n = 3
    put(c, x, top - 4 * mm, label, 11, bold=True)
    gx = x + 9 * mm
    c.setLineWidth(0.5)
    c.setStrokeGray(0.5)
    c.setDash(1.5, 1.5)
    for i in range(n):
        c.rect(gx + i * cw, top - carry, cw, carry)
    c.setDash()
    for r in range(3):
        for i in range(n):
            c.rect(gx + i * cw, top - carry - (r + 1) * ch, cw, ch)
    c.setStrokeGray(0)
    c.setLineWidth(1.2)
    c.line(gx - 6 * mm, top - carry - 2 * ch, gx + n * cw, top - carry - 2 * ch)
    c.setLineWidth(1)
    put(c, gx - 5 * mm, top - carry - 2 * ch + 2.3 * mm, "-", 16, bold=True)
    for r, num in enumerate((a, b)):
        for i, d in enumerate(num):
            put(c, gx + i * cw + 2.6 * mm, top - carry - (r + 1) * ch + 2.3 * mm, d, 15)
    return carry + 3 * ch


def squares(c, x, top, u=5.2 * mm):
    """两个相同正方形各分 4 格，重叠 1 格（涂色），整图 7 格。"""
    # 左下正方形 (0,0)；右上正方形 (1,1)
    cells = {}
    for ox, oy in ((0, 0), (1, 1)):
        for i in range(2):
            for j in range(2):
                cells[(ox + i, oy + j)] = cells.get((ox + i, oy + j), 0) + 1
    y0 = top - 3 * u
    for (i, j), k in cells.items():
        cx, cy = x + i * u, y0 + j * u
        if k == 2:
            c.setFillGray(0.6)
            c.rect(cx, cy, u, u, fill=1, stroke=0)
            c.setFillGray(0)
    c.setLineWidth(0.6)
    c.setDash(1.2, 1.0)
    for (i, j) in cells:
        c.rect(x + i * u, y0 + j * u, u, u)
    c.setDash()
    c.setLineWidth(1.3)
    for ox, oy in ((0, 0), (1, 1)):
        c.rect(x + ox * u, y0 + oy * u, 2 * u, 2 * u)
    c.setLineWidth(1)


def draw_practice(c):
    put(c, LM, H - 11 * mm, TITLE, 15, bold=True)
    put(c, LM, H - 16.5 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10)
    c.setStrokeGray(0.6)
    c.line(LM, H - 18.5 * mm, RM, H - 18.5 * mm)
    c.setStrokeGray(0)
    y = H - 24 * mm

    y = section(c, y, "一、计算")
    oral = ["80 - 36", "400 - 156", "160 x 2", "92 - 58", "500 - 147"]
    top = y + 4.5 * mm
    pos = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]
    for i, (e, (col, row)) in enumerate(zip(oral, pos)):
        xx = LM + col * 66 * mm
        yy = top - 5 * mm - row * 10.5 * mm
        put(c, xx, yy, f"({i + 1})", 11)
        put(c, xx + 8 * mm, yy, f"{e} = ______", 13)
    vh = vsub(c, LM + 140 * mm, top, "(6)", "860", "480")
    put(c, LM + 66 * mm, top - 5 * mm - 21 * mm, "(6) 用竖式计算，写在右边。", 10.5)
    y = top - vh - 6 * mm

    y = section(c, y, "二、填空")
    fills = [
        f"(7) ○35 x 3 的积是四位数，○里最小填 {BLANK}；○28 x 2 的积是三位数，○里最大填 {BLANK}。",
        f"(8) 6○0 x 5 的积小于 3200，○里最大填 {BLANK}；2○0 x 9 的积大于 2300，○里最小填 {BLANK}。",
        f"(9) 3○○ {DIV} 6，商的最高位上的数字最小是 {BLANK}，最大是 {BLANK}。",
        f"(10) ○47 {DIV} 7，要使商的中间有 0，○里可以填 {BLANK}。",
        f"(11) 3○4 {DIV} 7，要使商的末尾有 0，○里可以填 {BLANK}。",
    ]
    for f in fills:
        y = para(c, LM, y, f, lead=7 * mm)
    y -= 0.5 * mm

    y = section(c, y, "三、选择")
    y = para(c, LM, y, f"(12) 水果店运来 214 个橙子。店员把橙子装进果篮里出售，每个果篮装满要放 8 个橙子。这些橙子最多能装满多少篮？{BLANK}")
    y = para(c, LM + 8 * mm, y, "A. 25          B. 27          C. 26")
    y -= 1 * mm
    y = para(c, LM, y, f"(13) 湖边公园里有一个游船码头，码头长 150 米。码头上所有的游船最多可同时乘坐 192 人，每条游船可坐 6 人。学校的 4 个小组来公园游玩，每组 35 人。根据上面的信息不能解决下面哪个问题？{BLANK}")
    for o in ("A. 每条游船有多长？", "B. 这 4 个小组的所有同学同时坐游船，至少需要多少条游船？", "C. 码头上一共有多少条游船？"):
        y = para(c, LM + 8 * mm, y, o, width=RM - LM - 8 * mm)
    y -= 1.5 * mm

    y = section(c, y, "四、解决问题")
    gap = 8 * mm
    cw = (RM - LM - gap) / 2
    cols = [
        ("(14) 手工课上，小红用两张完全相同的正方形卡纸做拼贴画。下图是这两张卡纸部分重叠后组成的图形。如果整个图形表示 189，那么涂色部分表示多少？",
         "(15) 陶瓷工坊里有 6 名师傅，他们 4 天一共制作了 192 个瓷碗。平均 1 名师傅 1 天能制作多少个瓷碗？"),
        ("(16) 学校花坛里种了 8 排花，一共有 408 棵。平均每排约有 50 棵花吗？请写出你的解答。",
         "(17) 一列火车从甲城开往乙城，每小时行驶 120 千米。行驶 3 小时后，火车距离甲、乙两城的中点还有 20 千米。甲城和乙城相距多少千米？"),
    ]
    bottom = 11 * mm
    block = (y - bottom) / 2
    for r, row in enumerate(cols):
        yy = y - r * block
        for k, s in enumerate(row):
            xx = LM + k * (cw + gap)
            ye = para(c, xx, yy, s, width=cw)
            if r == 0 and k == 0:
                squares(c, xx + 2 * mm, ye + 3 * mm)
            c.setStrokeGray(0.6)
            c.setDash(1.2, 1.5)
            c.rect(xx, yy - block + 7 * mm, cw, (ye + 3.5 * mm) - (yy - block + 7 * mm))
            c.setDash()
            c.setStrokeGray(0)
    c.setStrokeGray(0)
    footer(c, 1, TITLE)
    c.showPage()
    print(f"block={block / mm:.1f}mm")


def draw_answers(c):
    put(c, LM, H - 18 * mm, "家长专用答案页（请勿先发给孩子）", 15, bold=True)
    put(c, LM, H - 25 * mm, TITLE, 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 28 * mm, RM, H - 28 * mm)
    c.setStrokeGray(0)
    y = H - 36 * mm
    A = [
        ("一、计算", [
            "(1) 80 - 36 = 44　【两位数口算退位】",
            "(2) 400 - 156 = 244　【三位数口算退位：百位借走 1】",
            "(3) 160 x 2 = 320　【末尾有 0 的乘法，12-24 写成 380】",
            "(4) 92 - 58 = 34　【两位数口算退位】",
            "(5) 500 - 147 = 353　【三位数口算退位：十位借完是 9 - 4 = 5】",
            "(6) 860 - 480 = 380　【减法想成乘法口诀，上次复测带提示】",
        ]),
        ("二、填空", [
            "(7) 3 和 4：335 x 3 = 1005（填 2 得 705）；428 x 2 = 856（填 5 得 1056）。　【积的位数】",
            "(8) 3 和 6：630 x 5 = 3150（填 4 得 3200）；260 x 9 = 2340（填 5 得 2250）。　【○里最大最小填】",
            f"(9) 最小 5，最大 6：30 {DIV} 6 = 5；39 {DIV} 6 = 6 余 3。　【商的最高位】",
            f"(10) 7：747 {DIV} 7 = 106 余 5。　【商中间有 0】",
            f"(11) 5：354 {DIV} 7 = 50 余 4。　【商末尾有 0】",
        ]),
        ("三、选择", [
            f"(12) C（26 篮）：214 {DIV} 8 = 26 余 6，余下 6 个装不满一篮。　【最多装满几盒，去尾】",
            f"(13) A：题中没有每条游船长度的信息。B：35 x 4 = 140，140 {DIV} 6 = 23 余 2，至少 24 条；C：192 {DIV} 6 = 32 条。　【「不能解决哪个问题」】",
        ]),
        ("四、解决问题", [
            f"(14) 189 {DIV} 7 = 27。整图 7 格，涂色 1 格。答：涂色部分表示 27。　【重叠正方形，先数整图几份】",
            f"(15) 192 {DIV} 6 {DIV} 4 = 8（个）。答：平均 1 名师傅 1 天能制作 8 个瓷碗。　【连除两次】",
            f"(16) 408 {DIV} 8 = 51（棵），51 只比 50 多 1。答：是，平均每排约有 50 棵花。　【看清「约」再下结论】",
            "(17) (120 x 3 + 20) x 2 = 760（千米）。到中点 380 千米，全程是它的 2 倍。答：甲城和乙城相距 760 千米。　【中点题，把中点当终点】",
        ]),
        ("说明", [
            "共 17 题。本页没有提示，请让孩子独立完成后再讲评。批改填空时请看草稿里有没有试算过程。",
            "未覆盖：第三、五、八单元；积和整千数比大小；「借完后十位剩几」单独提问；其余需抽查的错点。",
        ]),
    ]
    for head, items in A:
        y = section(c, y, head)
        for s in items:
            y = para(c, LM + 3 * mm, y, s, width=RM - LM - 3 * mm, size=10.5, lead=5.4 * mm)
            y -= 0.8 * mm
        y -= 2.5 * mm
    footer(c, 2, TITLE + " 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "掌握进度-无提示加练-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("掌握进度-无提示加练-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
