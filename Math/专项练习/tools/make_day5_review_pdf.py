#!/usr/bin/env python3
"""生成「冲90-第1周-Day5加练」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

重点：被减数十位是 0 的退位减法（隔 0）；兼练连续退位、换算后再减。
复用 make_day2_review_pdf.py 的字体、➗ 图片嵌入（assets/divide_u2797.png）与大空格竖式。
卷面除号一律为 U+2797（➗），不使用 ÷ 或 /。

依赖：reportlab
输出：Math/专项练习/冲90-第1周-Day5加练-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, LM, ROOT, W, H, footer, put, section, text_width, vgrid  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

TITLE = "冲90 第1周 Day5 当天加练"

PART1 = [
    ("100 − 37", 63), ("200 − 65", 135), ("300 − 148", 152),
    ("500 − 276", 224), ("700 − 430", 270), ("90 − 48", 42),
]

VERTICALS = [
    ("(7)", "702", "435", "267", "隔0：十位剩9，9−3=6"),
    ("(8)", "805", "367", "438", "15−7=8；9−6=3；7−3=4"),
    ("(9)", "600", "248", "352", "10−8=2；9−4=5；5−2=3"),
    ("(10)", "904", "576", "328", "14−6=8；9−7=2；8−5=3"),
    ("(11)", "703", "456", "247", "13−6=7；9−5=4；6−4=2"),
    ("(12)", "825", "639", "186", "连续退位：15−9=6；11−3=8；7−6=1"),
]


def oral_rows(c, y: float, items, start: int = 1, step: float = 9 * mm) -> float:
    colx = [LM, LM + 62 * mm, LM + 124 * mm]
    n = start
    for r in range(0, len(items), 3):
        for i, (expr, _) in enumerate(items[r : r + 3]):
            put(c, colx[i], y, f"({n})", 10)
            put(c, colx[i] + 9 * mm, y, f"{expr} = ______", 14)
            n += 1
        y -= step
    return y


def tip_box(c, y: float) -> float:
    """订正提示条：十位是 0 时先向百位借。"""
    box_h = 14 * mm
    c.setFillGray(0.93)
    c.rect(LM, y - box_h + 3 * mm, W - 2 * LM, box_h, fill=1, stroke=0)
    c.setFillGray(0)
    put(c, LM + 2 * mm, y, "订正提示：十位是 0 时，个位不够减 → 先向百位借 1 → 十位变成 10，", 11, bold=True)
    y -= 5.5 * mm
    put(c, LM + 2 * mm, y, "再借 1 给个位，十位剩 9。算完用加法验算：差 + 减数 = 被减数。", 11, bold=True)
    return y - 8 * mm


def draw_practice(c):
    put(c, LM, H - 14 * mm, "冲 90 · 第 1 周 · Day5 当天加练", 17, bold=True)
    put(c, LM, H - 20.5 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10.5)
    c.setStrokeGray(0.6)
    c.line(LM, H - 23.5 * mm, W - LM, H - 23.5 * mm)
    c.setStrokeGray(0)
    y = H - 29 * mm

    y = tip_box(c, y)

    y = section(c, y, "一、口算（十位是 0 的退位）　约 2 分钟")
    y = oral_rows(c, y, PART1)
    y -= 1 * mm

    y = section(c, y, "二、竖式　退位写上面小格；每题算完用加法验算（差 + 减数 = 被减数）")
    base.CW, base.CH = 11 * mm, 11.5 * mm
    top = y + 2 * mm
    xs = [LM, LM + 62 * mm, LM + 124 * mm]
    # 第一行：3 道隔 0
    h1 = vgrid(c, xs[0], top, "(7)", "702", "−", "435", ncols=4)
    vgrid(c, xs[1], top, "(8)", "805", "−", "367", ncols=4)
    vgrid(c, xs[2], top, "(9)", "600", "−", "248", ncols=4)
    top2 = top - h1 - 3 * mm
    # 第二行：2 道隔 0 + 1 道连续退位
    h2 = vgrid(c, xs[0], top2, "(10)", "904", "−", "576", ncols=4)
    vgrid(c, xs[1], top2, "(11)", "703", "−", "456", ncols=4)
    vgrid(c, xs[2], top2, "(12)", "825", "−", "639", ncols=4)
    y = top2 - h2 - 4 * mm

    c.setStrokeGray(0.5)
    c.setDash(2, 2)
    c.line(LM, y + 2 * mm, W - LM, y + 2 * mm)
    c.setDash()
    c.setStrokeGray(0)
    y -= 5 * mm

    y = section(c, y, "三、其他薄弱点（换算后再减 + 看符号）")
    put(c, LM, y, "(13)  4 厘米 − 6 毫米 = ______ 毫米　　先：4 厘米 = ______ 毫米", 12.5)
    y -= 8 * mm
    put(c, LM, y, "(14)  5 厘米 − 18 毫米 = ______ 毫米　　（先统一成毫米再减，别拼数字）", 12.5)
    y -= 8 * mm
    put(c, LM, y, "(15)  小明算 702 − 435 = 237。验算：237 + 435 = ______，和 702（相等 / 不相等）。", 12)
    y -= 7 * mm
    put(c, LM + 9 * mm, y, "正确差是 ______。", 12)
    y -= 8 * mm
    put(c, LM, y, "(16)  先圈符号再算：  8 − 2 = ____      8 × 2 = ____      540 " + DIV + " 9 = ____", 12.5)

    footer(c, 1, "冲90 第1周 Day5 当天加练　十位是0→先向百位借；算完差+减数验算")
    c.showPage()


def fmt_answers(items, start: int) -> str:
    return "  ".join(f"({start + i}) {a}" for i, (_, a) in enumerate(items))


def draw_answers(c):
    put(c, LM, H - 20 * mm, "家长专用 · 答案页（请勿先发给孩子）", 16, bold=True)
    put(c, LM, H - 28 * mm, "冲 90 · 第 1 周 · Day5 当天加练", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 31 * mm, W - LM, H - 31 * mm)
    c.setStrokeGray(0)
    y = H - 40 * mm
    lines = [
        ("一、口算（十位是 0 的退位）", ""),
        ("", fmt_answers(PART1, 1)),
        ("", "口诀：百位借 1 → 十位先变 10，再借给个位剩 9。例 100−37：个位 10−7=3，十位 9−3=6 → 63。"),
        ("二、竖式", ""),
        ("", "(7) 702−435=267（Day2/Day5 同错：十位剩 9，9−3=6，不是 3；12−5=7，6−4=2）"),
        ("", "(8) 805−367=438　(9) 600−248=352　(10) 904−576=328　(11) 703−456=247"),
        ("", "(12) 825−639=186（连续退位：15−9=6 后十位剩 1，不够再借成 11，11−3=8，百位 7−6=1）"),
        ("三、其他薄弱点", ""),
        ("", "(13) 先 4 厘米=40 毫米，再 40−6=34 毫米（不要拼成 46；拼接只用于「4厘米6毫米=46毫米」）"),
        ("", "(14) 5 厘米=50 毫米，50−18=32 毫米"),
        ("", "(15) 237+435=672 ≠ 702（不相等）；正确差 267（可用 267+435=702 验算）"),
        ("", f"(16) 6　16　60（8−2 与 8×2 不同；540{DIV}9 用乘法验：60×9=540）"),
        ("错点对照", ""),
        ("", "隔 0 退位 → 一全部、二(7)–(11)、三(15)；连续退位 → 二(12)；换算后再减 → 三(13)(14)；看符号/除法 → 三(16)。"),
        ("", "题量：共 16 题（口算 6＋竖式 6＋薄弱点 4）。"),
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
    footer(c, 2, "冲90 第1周 Day5 当天加练 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "冲90-第1周-Day5加练-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("冲90第1周Day5加练-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
