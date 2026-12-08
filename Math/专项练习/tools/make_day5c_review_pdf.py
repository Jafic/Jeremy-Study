#!/usr/bin/env python3
"""生成「冲90-第1周-Day5加练-C」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

重点：加练 B 竖式已过关；本页主攻口算/半口算——
1) 百位借走后要减 1（易 300−132=268，应为 168）；
2) 十位变成 9 后还要减减数的十位（易 400−138=292，应为 262）。
复用 make_day2_review_pdf.py 的字体与大空格竖式。

依赖：reportlab
输出：Math/专项练习/冲90-第1周-Day5加练-C-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import LM, ROOT, W, H, footer, put, section, text_width, vgrid  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

TITLE = "冲90 第1周 Day5 当天加练 C"

PART1 = [
    ("200 − 47", 153), ("300 − 125", 175), ("300 − 146", 154),
    ("400 − 138", 262), ("500 − 234", 266), ("600 − 352", 248),
    ("700 − 263", 437), ("800 − 347", 453), ("900 − 136", 764),
    ("100 − 38", 62),
]

VERTICALS = [
    ("(11)", "702", "435", "267", "维持：9−3=6；12−5=7；6−4=2"),
    ("(12)", "805", "347", "458", "15−7=8；9−4=5；7−3=4"),
    ("(13)", "604", "268", "336", "14−8=6；9−6=3；5−2=3"),
    ("(14)", "903", "456", "447", "13−6=7；9−5=4；8−4=4"),
    ("(15)", "800", "259", "541", "10−9=1；9−5=4；7−2=5"),
    ("(16)", "706", "328", "378", "16−8=8；9−2=7；6−3=3"),
]


def oral_rows(c, y: float, items, start: int = 1, step: float = 7.2 * mm) -> float:
    colx = [LM, LM + 62 * mm, LM + 124 * mm]
    n = start
    for r in range(0, len(items), 3):
        row = items[r : r + 3]
        for i, (expr, _) in enumerate(row):
            put(c, colx[i], y, f"({n})", 10)
            put(c, colx[i] + 9 * mm, y, f"{expr} = ______", 13)
            n += 1
        # last incomplete row: still advance
        if len(row) < 3 and len(row) == 1:
            # single leftover already drawn in col 0
            pass
        y -= step
    return y


def tip_box(c, y: float) -> float:
    """订正提示：百位借1后减1；十位变9后再减。"""
    box_h = 13.5 * mm
    c.setFillGray(0.93)
    c.rect(LM, y - box_h + 3 * mm, W - 2 * LM, box_h, fill=1, stroke=0)
    c.setFillGray(0)
    put(c, LM + 2 * mm, y, "口算默念：① 百位借走后还剩几？（别写成 268）② 十位变成 9 之后，", 11, bold=True)
    y -= 5.2 * mm
    put(c, LM + 2 * mm, y, "还要减减数的十位！（别停在 9 写成 292）拿不准就旁竖一下。", 11, bold=True)
    return y - 7 * mm


def draw_practice(c):
    put(c, LM, H - 13 * mm, "冲 90 · 第 1 周 · Day5 当天加练 C", 16, bold=True)
    put(c, LM, H - 19 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10.5)
    c.setStrokeGray(0.6)
    c.line(LM, H - 21.5 * mm, W - LM, H - 21.5 * mm)
    c.setStrokeGray(0)
    y = H - 26.5 * mm

    y = tip_box(c, y)

    y = section(c, y, "一、口算（盯百位借 1 + 十位 9 再减）　约 3 分钟")
    y = oral_rows(c, y, PART1)
    y -= 0.5 * mm

    y = section(c, y, "二、竖式巩固　退位写上面小格；每题算完用加法验算")
    base.CW, base.CH = 10.5 * mm, 11 * mm
    top = y + 1.5 * mm
    xs = [LM, LM + 62 * mm, LM + 124 * mm]
    h1 = vgrid(c, xs[0], top, "(11)", "702", "−", "435", ncols=4)
    vgrid(c, xs[1], top, "(12)", "805", "−", "347", ncols=4)
    vgrid(c, xs[2], top, "(13)", "604", "−", "268", ncols=4)
    top2 = top - h1 - 2.5 * mm
    h2 = vgrid(c, xs[0], top2, "(14)", "903", "−", "456", ncols=4)
    vgrid(c, xs[1], top2, "(15)", "800", "−", "259", ncols=4)
    vgrid(c, xs[2], top2, "(16)", "706", "−", "328", ncols=4)
    y = top2 - h2 - 3 * mm

    c.setStrokeGray(0.5)
    c.setDash(2, 2)
    c.line(LM, y + 1.5 * mm, W - LM, y + 1.5 * mm)
    c.setDash()
    c.setStrokeGray(0)
    y -= 4.5 * mm

    y = section(c, y, "三、半口算盯数位 + 订正")
    put(c, LM, y, "(17)  小明算 300 − 132 = 268。个位、十位对；百位借走后应是 ____，正确差 ______。", 11.5)
    y -= 6.5 * mm
    put(c, LM, y, "(18)  小红算 400 − 138 = 292。十位停在 ____，忘记再减 ____；9 − 3 = ____，正确差 ______。", 11.5)
    y -= 6.5 * mm
    put(c, LM, y, "(19)  半口算：500 − 247 → 个位 ____；十位 9 − 4 = ____；百位 ____；差 ______。", 11.5)
    y -= 6.5 * mm
    put(c, LM, y, "(20)  验算：168 + 132 = ______，和 300（相等 / 不相等）。", 12)

    footer(c, 1, "冲90 第1周 Day5 加练C　口算：百位−1；十位9再减")
    c.showPage()


def fmt_answers(items, start: int) -> str:
    return "  ".join(f"({start + i}) {a}" for i, (_, a) in enumerate(items))


def draw_answers(c):
    put(c, LM, H - 20 * mm, "家长专用 · 答案页（请勿先发给孩子）", 16, bold=True)
    put(c, LM, H - 28 * mm, "冲 90 · 第 1 周 · Day5 当天加练 C", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 31 * mm, W - LM, H - 31 * mm)
    c.setStrokeGray(0)
    y = H - 40 * mm
    lines = [
        ("一、口算（盯百位借 1 + 十位 9 再减）", ""),
        ("", fmt_answers(PART1, 1)),
        ("", "口诀：借完百位 −1；十位剩 9 后再减减数的十位。例 400−138：个位 10−8=2，十位 9−3=6，百位 3 → 262（不是 292）。例 300−132：百位借后剩 1 → 168（不是 268）。"),
        ("二、竖式巩固", ""),
        ("", "(11) 702−435=267（维持过关：十位 9−3=6）"),
        ("", "(12) 805−347=458　(13) 604−268=336　(14) 903−456=447"),
        ("", "(15) 800−259=541　(16) 706−328=378"),
        ("三、半口算盯数位 + 订正", ""),
        ("", "(17) 百位 1；正确差 168"),
        ("", "(18) 停在 9，忘记减 3；9−3=6；正确差 262"),
        ("", "(19) 个位 3；十位 5；百位 4；差 253"),
        ("", "(20) 168+132=300，相等"),
        ("错点对照", ""),
        ("", "口算丢百位借1 → 一(2)(3)(7)等、三(17)(20)；十位停在9未再减 → 一(4)(5)(6)(8)等、三(18)(19)；竖式隔0维持 → 二全部。"),
        ("", "题量：共 20 题（口算 10＋竖式 6＋订正半口算 4）。主攻口算数位，竖式巩固防回潮。"),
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
    footer(c, 2, "冲90 第1周 Day5 加练C 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "冲90-第1周-Day5加练-C-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("冲90第1周Day5加练C-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
