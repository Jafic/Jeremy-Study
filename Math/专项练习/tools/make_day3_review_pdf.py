#!/usr/bin/env python3
"""生成「冲90-第1周-Day3加练」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

结构：上半纯加减「看符号」；下半加减乘除混排纠错；全页多题得数含 0 或 6，并设「写清楚 0 和 6」练字格。
复用 make_day2_review_pdf.py 的字体、➗ 图片嵌入（assets/divide_u2797.png）与大空格竖式。
卷面除号一律为 U+2797（➗），不使用 ÷ 或 /。

依赖：reportlab
输出：Math/专项练习/冲90-第1周-Day3加练-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, LM, ROOT, W, H, footer, put, section, text_width, vgrid  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

TITLE = "冲90 第1周 Day3 当天加练"

# 一、纯加减（先圈符号）
PART1 = [
    ("9 − 3", 6), ("4 + 2", 6), ("8 − 2", 6),
    ("6 + 3", 9), ("7 − 4", 3), ("5 + 1", 6),
    ("60 − 6", 54), ("50 + 10", 60), ("100 − 40", 60),
    ("600 + 6", 606), ("120 − 20", 100), ("56 + 4", 60),
]

# 二、混排口算
PART2 = [
    ("8 × 2", 16), ("8 − 2", 6), (f"54 {DIV} 9", 6),
    ("7 + 3", 10), ("5 × 6", 30), (f"540 {DIV} 9", 60),
    ("3 + 3", 6), ("3 × 3", 9), ("20 × 3", 60),
    ("100 − 4", 96), (f"600 {DIV} 6", 100), ("4 × 4", 16),
]


def oral_rows(c, y: float, items, start: int = 1, step: float = 9.5 * mm) -> float:
    colx = [LM, LM + 62 * mm, LM + 124 * mm]
    n = start
    for r in range(0, len(items), 3):
        for i, (expr, _) in enumerate(items[r : r + 3]):
            put(c, colx[i], y, f"({n})", 10)
            put(c, colx[i] + 9 * mm, y, f"{expr} = ______", 14)
            n += 1
        y -= step
    return y


def write_grid(c, x: float, y_top: float, cols: int = 4, rows: int = 3, cell: float = 9 * mm):
    """0 / 6 练字格：每行先描示范字再自己写。"""
    c.setLineWidth(0.4)
    c.setStrokeGray(0.55)
    for r in range(rows):
        for k in range(cols):
            c.rect(x + k * cell, y_top - (r + 1) * cell, cell, cell)
    c.setStrokeGray(0)
    c.setLineWidth(1)
    c.setFillGray(0.65)
    for r, t in enumerate(["0", "6", "0"][:rows]):
        put(c, x + cell * 0.25, y_top - (r + 1) * cell + cell * 0.28, t, 16)
    c.setFillGray(0)


def trace_strip(c, y_top: float):
    """页脚「写清楚 0 和 6」：灰字示范 + 空格自己写。"""
    put(c, LM, y_top, "写清楚 0 和 6　先描灰字，再在空格里各写一遍", 11, bold=True)
    h = 10 * mm
    y = y_top - 3 * mm - h
    c.setLineWidth(0.4)
    c.setStrokeGray(0.55)
    x = LM
    for t in "0" * 1 + "_" * 4 + "6" + "_" * 4:
        c.rect(x, y, 11 * mm, h)
        if t != "_":
            c.setFillGray(0.65)
            put(c, x + 3 * mm, y + 2.8 * mm, t, 17)
            c.setFillGray(0)
        x += 11 * mm
    y -= h + 2 * mm
    x = LM
    for t, w in (("60", 15), ("106", 21), ("600", 20)):
        for k in range(3):
            c.rect(x, y, w * mm, h)
            if k == 0:
                c.setFillGray(0.65)
                put(c, x + 2.5 * mm, y + 2.8 * mm, t, 17)
                c.setFillGray(0)
            x += w * mm
    c.setStrokeGray(0)
    c.setLineWidth(1)


def draw_practice(c):
    put(c, LM, H - 15 * mm, "冲 90 · 第 1 周 · Day3 当天加练", 17, bold=True)
    put(c, LM, H - 22 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10.5)
    c.setStrokeGray(0.6)
    c.line(LM, H - 25 * mm, W - LM, H - 25 * mm)
    c.setStrokeGray(0)
    y = H - 33 * mm

    y = section(c, y, "一、看符号（只有加减）　先把 + 或 − 圈出来，再算")
    y = oral_rows(c, y, PART1)
    y -= 1 * mm

    base.CW, base.CH = 10.5 * mm, 11.5 * mm
    top = y + 3 * mm
    put(c, LM, top, "竖式（进位 / 退位写上面小格）", 10)
    top -= 3 * mm
    h = vgrid(c, LM, top, "(13)", "349", "+", "255", ncols=4)
    vgrid(c, LM + 60 * mm, top, "(14)", "700", "−", "94", ncols=4)

    gx = LM + 123 * mm
    put(c, gx, top - 4 * mm, "写清楚 0 和 6", 11, bold=True)
    write_grid(c, gx, top - 7 * mm)
    put(c, gx, top - 7 * mm - 27 * mm - 4 * mm, "0 圆圆闭口，6 有弯尾巴", 8.5)
    y = top - h - 4 * mm

    c.setStrokeGray(0.5)
    c.setDash(2, 2)
    c.line(LM, y + 2 * mm, W - LM, y + 2 * mm)
    c.setDash()
    c.setStrokeGray(0)
    y -= 5 * mm

    y = section(c, y, "二、混排纠错　先圈符号：+ − × " + DIV)
    y = oral_rows(c, y, PART2, start=15)
    y -= 2 * mm

    y = section(c, y, "三、小心口诀串味")
    put(c, LM, y, "(27)  6 + 3 = ____    6 × 3 = ____    9 − 3 = ____    9 " + DIV + " 3 = ____", 13)
    y -= 8 * mm
    put(c, LM, y, "(28)  小明把 8 − 2 算成 16，他把「−」看成了「____」，正确得数是 ______。", 12.5)
    y -= 8 * mm
    put(c, LM, y, "(29)  在 ○ 里填 + − × " + DIV + "：  6 ○ 6 = 12    6 ○ 6 = 36    6 ○ 6 = 0    6 ○ 6 = 1", 12.5)
    y -= 8 * mm
    put(c, LM, y, "(30)  盘里有 4 个桃，又放进 2 个，共 ____ 个。算式：__________   (+ 还是 ×？)", 12.5)
    y -= 8 * mm
    put(c, LM, y, "(31)  一共 60 颗糖，分给 6 人，每人 ____ 颗。算式：__________________", 12.5)

    y -= 8 * mm
    put(c, LM, y, "(32)  60 − 6 = ____    106 − 100 = ____    16 + 44 = ____    600 " + DIV + " 10 = ____", 13)
    y -= 10 * mm
    trace_strip(c, y)

    footer(c, 1, "冲90 第1周 Day3 当天加练　写清楚 0 和 6：得数里的 0 别写成 6！先圈 + − × " + DIV)
    c.showPage()


def fmt_answers(items, start: int) -> str:
    return "  ".join(f"({start + i}) {a}" for i, (_, a) in enumerate(items))


def draw_answers(c):
    put(c, LM, H - 20 * mm, "家长专用 · 答案页（请勿先发给孩子）", 16, bold=True)
    put(c, LM, H - 28 * mm, "冲 90 · 第 1 周 · Day3 当天加练", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 31 * mm, W - LM, H - 31 * mm)
    c.setStrokeGray(0)
    y = H - 40 * mm
    lines = [
        ("一、看符号（纯加减）", ""),
        ("", fmt_answers(PART1, 1)),
        ("", "竖式：(13) 349+255=604（9+5=14 进 1；4+5+1=10 进 1；3+2+1=6）　(14) 700−94=606（隔 0 退位，十位 9）"),
        ("二、混排纠错", ""),
        ("", fmt_answers(PART2, 15)),
        ("三、小心口诀串味", ""),
        ("", f"(27) 9  18  6  3（加法 6+3 与乘法 6×3 不同；9−3 与 9{DIV}3 也不同）"),
        ("", "(28) 看成「×」；8−2=6"),
        ("", f"(29) 依次填：+、×、−、{DIV}（6+6=12，6×6=36，6−6=0，6{DIV}6=1）"),
        ("", "(30) 4+2=6（个）　又放进=合起来用加法，不是 4×2"),
        ("", f"(31) 60{DIV}6=10（颗）"),
        ("", f"(32) 54  6  60  60（60−6=54；106−100=6；16+44=60；600{DIV}10=60）"),
        ("得数含 0 或 6 的题", ""),
        ("", "一、二两部分共 26 小题（含 2 道竖式），其中 22 题得数含 0 或 6（如 60、606、100、96、16、604）；三里 (27)(28)(29)(30)(32) 也有 0 或 6。写完检查 0 是否闭口、6 是否有弯尾巴。"),
    ]
    for head, body in lines:
        if head:
            y -= 3 * mm
            put(c, LM, y, head, 12, bold=True)
            y -= 7 * mm
        else:
            cur = ""
            for ch in body:
                if text_width(cur + ch, 10.5) > (W - 2 * LM - 4 * mm):
                    put(c, LM + 3 * mm, y, cur, 10.5)
                    y -= 6 * mm
                    cur = ch
                else:
                    cur += ch
            if cur:
                put(c, LM + 3 * mm, y, cur, 10.5)
                y -= 6 * mm
    y -= 4 * mm
    put(c, LM, y, "错点对照：看符号 → 一、三(27)(28)(29)；口诀串味 → 二(16)(17)(21)(22)；", 10)
    y -= 6 * mm
    put(c, LM + 3 * mm, y, f"除法口算 540{DIV}9 → 二(20)；加法进位 → 一(13)；退位隔 0 → 一(14)；0/6 书写 → 全页 + 练字格。", 10)
    footer(c, 2, "冲90 第1周 Day3 当天加练 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "冲90-第1周-Day3加练-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("冲90第1周Day3加练-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
