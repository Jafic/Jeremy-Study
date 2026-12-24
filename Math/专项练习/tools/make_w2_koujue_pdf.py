#!/usr/bin/env python3
"""生成「冲90-第2周-口诀混淆加练」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

重点：减法时调用乘法口诀。例 16−8 想成「二八十六」得 2；9−3 想成「三三得九」得 3。
第 2 周 Day4 (15) 因此把 860−480 写成 320。
结构：页眉提示先说「这是减」；一、先圈符号的加减口算；二、同一组数减/除/乘对照；
三、含借位的三位数竖式并要求加法验算；四、订正原错。
复用 make_day2_review_pdf.py 的字体、➗ 图片嵌入（assets/divide_u2797.png）与大空格竖式。
卷面除号一律为 U+2797（➗），不使用 ÷ 或 /。

依赖：reportlab
输出：Math/专项练习/冲90-第2周-口诀混淆加练-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, LM, ROOT, W, H, footer, put, section, text_width, vgrid  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

TITLE = "冲90 第2周 口诀混淆当天加练"
RM = W - LM

# 一、先圈符号：易串口诀的加减
PART1 = [
    ("16 − 8", 8),
    ("9 − 3", 6),
    ("18 − 6", 12),
    ("24 − 8", 16),
    ("12 − 4", 8),
    ("18 − 9", 9),
    ("6 + 3", 9),
    ("8 + 8", 16),
    ("4 + 8", 12),
]

# 二、同一组数：减 / 除 / 乘
# (减式, 减得, 被除, 除数, 商, 因数a, 因数b, 积)
CONTRAST = [
    ("16 − 8", 8, "16", "8", 2, "8", "2", 16),
    ("9 − 3", 6, "9", "3", 3, "3", "3", 9),
    ("18 − 6", 12, "18", "6", 3, "6", "3", 18),
    ("24 − 8", 16, "24", "8", 3, "8", "3", 24),
    ("12 − 4", 8, "12", "4", 3, "4", "3", 12),
]

VERTICALS = [
    ("(25)", "860", "480", "380", "十位借位后 16−8=8，不是「二八十六」得 2"),
    ("(26)", "960", "480", "480", "十位再遇 16−8=8；差 + 减数 = 被减数"),
    ("(27)", "702", "435", "267", "隔 0：十位剩 9，9−3=6，不是「三三得九」得 3"),
]


def oral_rows(c, y: float, items, start: int = 1, step: float = 8.4 * mm) -> float:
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
    box_h = 14 * mm
    c.setFillGray(0.93)
    c.rect(LM, y - box_h + 3 * mm, W - 2 * LM, box_h, fill=1, stroke=0)
    c.setFillGray(0)
    put(c, LM + 2 * mm, y, "先说「这是减」。减法不用口诀：16 − 8 不要想「二八十六」得 2；", 11, bold=True)
    y -= 5.5 * mm
    put(c, LM + 2 * mm, y, "9 − 3 不要想「三三得九」得 3。先圈运算符号，再算。减完用加法回验。", 11, bold=True)
    return y - 7.5 * mm


def contrast_row(c, y: float, n: int, item) -> float:
    sub, _, dividend, divisor, _, fa, fb, _ = item
    put(c, LM, y, f"({n})", 10)
    put(c, LM + 8 * mm, y, f"{sub} = ______", 12.5)
    put(c, LM + 62 * mm, y, f"({n + 1})", 10)
    put(c, LM + 70 * mm, y, f"{dividend} {DIV} {divisor} = ______", 12.5)
    put(c, LM + 124 * mm, y, f"({n + 2})", 10)
    put(c, LM + 132 * mm, y, f"{fa} × {fb} = ______", 12.5)
    return y - 8.2 * mm


def wrap_put(c, y: float, body: str, size: float = 10.5) -> float:
    limit = W - 2 * LM - 4 * mm
    cur = ""
    for ch in body:
        trial = cur + ch
        if cur and text_width(trial, size) > limit:
            # 避免把句号、顿号单独甩到下一行
            if ch in "。，、；：）」』":
                put(c, LM + 3 * mm, y, trial, size)
                y -= 5.5 * mm
                cur = ""
                continue
            put(c, LM + 3 * mm, y, cur, size)
            y -= 5.5 * mm
            cur = ch
        else:
            cur = trial
    if cur:
        put(c, LM + 3 * mm, y, cur, size)
        y -= 5.5 * mm
    return y


def draw_practice(c):
    put(c, LM, H - 13 * mm, "冲 90 · 第 2 周 · 口诀混淆当天加练", 16, bold=True)
    put(c, LM, H - 19 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10.5)
    c.setStrokeGray(0.6)
    c.line(LM, H - 21.5 * mm, RM, H - 21.5 * mm)
    c.setStrokeGray(0)
    y = H - 26.5 * mm

    y = tip_box(c, y)

    y = section(c, y, "一、先圈符号再算（加减，易串口诀）　约 3 分钟")
    y = oral_rows(c, y, PART1)
    y -= 0.4 * mm

    y = section(c, y, "二、对照：同一组数，减 / 除 / 乘　先圈符号再算")
    n = 10
    for item in CONTRAST:
        y = contrast_row(c, y, n, item)
        n += 3
    y -= 0.6 * mm

    y = section(c, y, "三、竖式　大空格；借位写上面小格；每题用加法验算（差 + 减数 = 被减数）")
    base.CW, base.CH = 11 * mm, 13.5 * mm
    top = y + 1.5 * mm
    xs = [LM, LM + 59 * mm, LM + 118 * mm]
    h = 0
    for i, (lab, a, b, _, _) in enumerate(VERTICALS):
        h = vgrid(c, xs[i], top, lab, a, "−", b, ncols=4)
    y = top - h - 6 * mm
    for lab, a, b, _, _ in VERTICALS:
        put(c, LM, y, f"{lab}  验算：________ + ________ = ________", 12)
        y -= 6.4 * mm
    y -= 2.5 * mm

    c.setStrokeGray(0.5)
    c.setDash(2, 2)
    c.line(LM, y + 2 * mm, RM, y + 2 * mm)
    c.setDash()
    c.setStrokeGray(0)
    y -= 5 * mm

    y = section(c, y, "四、订正原错　先说「这是减」")
    put(c, LM, y, "(28)  有人算 16 − 8 = 2。他把减法想成了口诀「____________」。", 12)
    y -= 7 * mm
    put(c, LM + 9 * mm, y, "正确：16 − 8 = ______。用加法回验：8 + 8 = ______。", 12)
    y -= 7.5 * mm
    put(c, LM, y, "(29)  860 − 480 若写成 320：480 + 320 = ______，和 860（相等 / 不相等）。", 12)
    y -= 7 * mm
    put(c, LM + 9 * mm, y, "正确差是 ______。再验算：480 + ______ = 860。", 12)

    footer(c, 1, "冲90 第2周 口诀混淆加练　先说「这是减」；减法不用口诀；先圈符号")
    c.showPage()


def fmt_answers(items, start: int) -> str:
    return "  ".join(f"({start + i}) {a}" for i, (_, a) in enumerate(items))


def draw_answers(c):
    put(c, LM, H - 18 * mm, "家长专用 · 答案页（请勿先发给孩子）", 15, bold=True)
    put(c, LM, H - 25 * mm, "冲 90 · 第 2 周 · 口诀混淆当天加练", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 28 * mm, RM, H - 28 * mm)
    c.setStrokeGray(0)
    y = H - 36 * mm
    lines = [
        ("一、先圈符号再算（加减）", ""),
        ("", fmt_answers(PART1, 1)),
        ("", "易错：16−8 想成「二八十六」写成 2（应是 8）；9−3 想成「三三得九」写成 3（应是 6）。"),
        ("", "加法先圈「+」：6+3=9（不是 18）；8+8=16（不是 64）；4+8=12（不是 32）。"),
        ("二、对照：同一组数，减 / 除 / 乘", ""),
    ]
    n = 10
    for sub, sa, dividend, divisor, q, fa, fb, prod in CONTRAST:
        lines.append(
            ("", f"({n}) {sub}={sa}　　({n + 1}) {dividend} {DIV} {divisor}={q}　　({n + 2}) {fa} × {fb}={prod}")
        )
        n += 3
    lines.extend(
        [
            ("", "同一组数，符号不同得数不同。先圈符号：减不用口诀；除、乘才用口诀。"),
            ("三、竖式（每题加法验算）", ""),
            ("", "(25) 860−480=380。个位 0−0=0；十位 6 不够减 8，借位后 16−8=8；百位 7−4=3。"),
            ("", "　　验算：480+380=860。若误写成 320，则 480+320=800≠860。"),
            ("", "(26) 960−480=480。十位同样 16−8=8。验算：480+480=960。"),
            ("", "(27) 702−435=267。隔 0 后十位 9−3=6（不是 3）。验算：435+267=702。"),
            ("四、订正原错", ""),
            ("", "(28) 口诀「二八十六」；16−8=8；8+8=16。"),
            ("", "(29) 480+320=800，不相等；正确差 380；480+380=860。"),
            ("错点对照", ""),
            ("", "易串口诀的加减 → 一全部、四(28)；同一组数减/除/乘对照 → 二全部；"),
            ("", "借位三位数减（16−8、9−3）+ 加法验算 → 三全部、四(29)。"),
            ("", "题量：共 29 题（口算 9＋对照 15＋竖式 3＋订正 2）。练习 1 页。"),
        ]
    )

    for head, body in lines:
        if head:
            y -= 2 * mm
            put(c, LM, y, head, 11.5, bold=True)
            y -= 6 * mm
        else:
            y = wrap_put(c, y, body, 10)
    footer(c, 2, "冲90 第2周 口诀混淆加练 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "冲90-第2周-口诀混淆加练-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("冲90第2周口诀混淆加练-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
