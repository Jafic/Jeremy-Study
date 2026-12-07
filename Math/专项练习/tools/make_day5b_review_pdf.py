#!/usr/bin/env python3
"""生成「冲90-第1周-Day5加练-B」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

重点：被减数十位是 0，且减数十位是 3 → 借完后十位出现 9−3（易写成 3）。
复用 make_day2_review_pdf.py 的字体、➗ 图片嵌入与大空格竖式。
卷面除号一律为 U+2797（➗），不使用 ÷ 或 /。

依赖：reportlab
输出：Math/专项练习/冲90-第1周-Day5加练-B-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, LM, ROOT, W, H, footer, put, section, text_width, vgrid  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

TITLE = "冲90 第1周 Day5 当天加练 B"

PART1 = [
    ("100 − 37", 63), ("200 − 35", 165), ("300 − 132", 168),
    ("400 − 138", 262), ("500 − 234", 266), ("600 − 331", 269),
]

VERTICALS = [
    ("(7)", "702", "435", "267", "隔0：十位剩9，9−3=6"),
    ("(8)", "803", "437", "366", "13−7=6；9−3=6；7−4=3"),
    ("(9)", "604", "238", "366", "14−8=6；9−3=6；5−2=3"),
    ("(10)", "905", "536", "369", "15−6=9；9−3=6；8−5=3"),
    ("(11)", "800", "436", "364", "10−6=4；9−3=6；7−4=3"),
    ("(12)", "706", "339", "367", "16−9=7；9−3=6；6−3=3"),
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
    """订正提示条：借完十位是 9，9−3=6，不是 3。"""
    box_h = 14 * mm
    c.setFillGray(0.93)
    c.rect(LM, y - box_h + 3 * mm, W - 2 * LM, box_h, fill=1, stroke=0)
    c.setFillGray(0)
    put(c, LM + 2 * mm, y, "订正提示：十位是 0 时，个位不够减 → 先向百位借 1 → 十位变成 10，", 11, bold=True)
    y -= 5.5 * mm
    put(c, LM + 2 * mm, y, "再借 1 给个位，十位剩 9。9 − 3 = 6，不是 3！（别跟 3×3 串味）", 11, bold=True)
    return y - 8 * mm


def draw_practice(c):
    put(c, LM, H - 14 * mm, "冲 90 · 第 1 周 · Day5 当天加练 B", 17, bold=True)
    put(c, LM, H - 20.5 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10.5)
    c.setStrokeGray(0.6)
    c.line(LM, H - 23.5 * mm, W - LM, H - 23.5 * mm)
    c.setStrokeGray(0)
    y = H - 29 * mm

    y = tip_box(c, y)

    y = section(c, y, "一、口算（十位是 0，且会遇到 9−3）　约 2 分钟")
    y = oral_rows(c, y, PART1)
    y -= 1 * mm

    y = section(c, y, "二、竖式　退位写上面小格；每题算完用加法验算（差 + 减数 = 被减数）")
    base.CW, base.CH = 11 * mm, 11.5 * mm
    top = y + 2 * mm
    xs = [LM, LM + 62 * mm, LM + 124 * mm]
    h1 = vgrid(c, xs[0], top, "(7)", "702", "−", "435", ncols=4)
    vgrid(c, xs[1], top, "(8)", "803", "−", "437", ncols=4)
    vgrid(c, xs[2], top, "(9)", "604", "−", "238", ncols=4)
    top2 = top - h1 - 3 * mm
    h2 = vgrid(c, xs[0], top2, "(10)", "905", "−", "536", ncols=4)
    vgrid(c, xs[1], top2, "(11)", "800", "−", "436", ncols=4)
    vgrid(c, xs[2], top2, "(12)", "706", "−", "339", ncols=4)
    y = top2 - h2 - 4 * mm

    c.setStrokeGray(0.5)
    c.setDash(2, 2)
    c.line(LM, y + 2 * mm, W - LM, y + 2 * mm)
    c.setDash()
    c.setStrokeGray(0)
    y -= 5 * mm

    y = section(c, y, "三、订正 + 验算（盯住 9−3）")
    put(c, LM, y, "(13)  小明算 702 − 435 = 237。借完后十位是 ____；9 − 3 = ____（不是 3）。", 12)
    y -= 7 * mm
    put(c, LM + 9 * mm, y, "正确差是 ______。", 12)
    y -= 8 * mm
    put(c, LM, y, "(14)  用加法验算：267 + 435 = ______，和 702（相等 / 不相等）。", 12.5)
    y -= 8 * mm
    put(c, LM, y, "(15)  小红算 800 − 436，十位写成了 3。她把 9 − 3 看成了 ____。正确差是 ______。", 12)

    footer(c, 1, "冲90 第1周 Day5 加练B　借完十位是9；9−3=6，不是3")
    c.showPage()


def fmt_answers(items, start: int) -> str:
    return "  ".join(f"({start + i}) {a}" for i, (_, a) in enumerate(items))


def draw_answers(c):
    put(c, LM, H - 20 * mm, "家长专用 · 答案页（请勿先发给孩子）", 16, bold=True)
    put(c, LM, H - 28 * mm, "冲 90 · 第 1 周 · Day5 当天加练 B", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 31 * mm, W - LM, H - 31 * mm)
    c.setStrokeGray(0)
    y = H - 40 * mm
    lines = [
        ("一、口算（十位是 0，且会遇到 9−3）", ""),
        ("", fmt_answers(PART1, 1)),
        ("", "口诀：百位借 1 → 十位先变 10，再借给个位剩 9；再减 3 得 6。例 100−37：个位 10−7=3，十位 9−3=6 → 63。"),
        ("二、竖式", ""),
        ("", "(7) 702−435=267（经典：十位剩 9，9−3=6，不是 3；12−5=7，6−4=2）"),
        ("", "(8) 803−437=366　(9) 604−238=366　(10) 905−536=369"),
        ("", "(11) 800−436=364　(12) 706−339=367（每题十位都是 9−3=6）"),
        ("三、订正 + 验算", ""),
        ("", "(13) 十位是 9；9−3=6；正确差 267"),
        ("", "(14) 267+435=702，相等"),
        ("", "(15) 看成了 3（口诀串味）；正确差 364"),
        ("错点对照", ""),
        ("", "隔 0 退位后 9−3（易写成 3）→ 一全部、二全部、三(13)(15)；加法验算 → 三(14)、二每题自验。"),
        ("", "题量：共 15 题（口算 6＋竖式 6＋订正验算 3）。专注「十位留 9，减 3 得 6」。"),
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
    footer(c, 2, "冲90 第1周 Day5 加练B 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "冲90-第1周-Day5加练-B-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("冲90第1周Day5加练B-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
