#!/usr/bin/env python3
"""生成「巩固练习-2026-12-31」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

练习页不印提示公式或解题提示。
复用 make_mastery_review_pdf.py 的排版工具。
加减乘用 ASCII：+ - x；除号用 U+2797（➗）。

依赖：reportlab
输出：Math/专项练习/巩固练习-2026-12-31-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, ROOT, H  # noqa: E402
from make_mastery_review_pdf import LM, RM, footer, para, put, section  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

TITLE = "巩固练习 · 2026-12-31"
SIZE = 12
BLANK = "(      )"

FILLS = [
    f"(1) 4○0 x 6 的积大于 2700，○里最小填 {BLANK}。",
    f"(2) 7○0 x 5 的积小于 3800，○里最大填 {BLANK}。",
    f"(3) 3○0 x 8 的积大于 2800，○里最小填 {BLANK}。",
    f"(4) 9○0 x 4 的积小于 3700，○里最大填 {BLANK}。",
    f"(5) 4○○ {DIV} 6，商的最高位上的数字最小是 {BLANK}，最大是 {BLANK}。",
    f"(6) 3○○ {DIV} 5，商的最高位上的数字最大是 {BLANK}，最小是 {BLANK}。",
    f"(7) 2○○ {DIV} 7，商的最高位上的数字最小是 {BLANK}，最大是 {BLANK}。",
    f"(8) 8○○ {DIV} 9，商的最高位上的数字最大是 {BLANK}，最小是 {BLANK}。",
]

WORDS = [
    "(9) 学校食堂买来 672 千克大米。食堂计划每天用 80 千克大米，实际只用了 6 天就把这些大米全部用完了。实际每天比计划多用多少千克？",
    "(10) 文具店运来 252 支圆珠笔。店员计划每盒装 7 支圆珠笔，实际一共装了 30 盒。实际比计划少装了多少盒？",
    "(11) 一辆货车从甲城开往乙城，两城之间的公路长 540 千米。货车已经行驶了 4 小时，平均每小时行驶 95 千米。货车已经行驶了多少千米？",
]

ANSWERS = [
    ("一、填空", [
        "(1) 6：460 x 6 = 2760（填 5 得 2700，没有大于 2700）。　【○里最大最小填】",
        "(2) 5：750 x 5 = 3750（填 6 得 3800，没有小于 3800）。　【○里最大最小填】",
        "(3) 6：360 x 8 = 2880（填 5 得 2800，没有大于 2800）。　【○里最大最小填】",
        "(4) 2：920 x 4 = 3680（填 3 得 3720，没有小于 3700）。　【○里最大最小填】",
        f"(5) 最小 6，最大 8：40 {DIV} 6 = 6 余 4；49 {DIV} 6 = 8 余 1。　【商的最高位】",
        f"(6) 最大 7，最小 6：39 {DIV} 5 = 7 余 4；30 {DIV} 5 = 6。　【商的最高位】",
        f"(7) 最小 2，最大 4：20 {DIV} 7 = 2 余 6；29 {DIV} 7 = 4 余 1。　【商的最高位】",
        f"(8) 最大 9，最小 8：89 {DIV} 9 = 9 余 8；80 {DIV} 9 = 8 余 8。　【商的最高位】",
    ]),
    ("二、解决问题", [
        f"(9) 672 {DIV} 6 = 112（千克），112 - 80 = 32（千克）。答：实际每天比计划多用 32 千克。　【计划与实际比较；写答句；核对题目里的数】",
        f"(10) 252 {DIV} 7 = 36（盒），36 - 30 = 6（盒）。答：实际比计划少装了 6 盒。　【计划与实际比较；写答句；核对题目里的数】",
        "(11) 95 x 4 = 380（千米）。答：货车已经行驶了 380 千米。　【答案单位用千米】",
    ]),
    ("说明", [
        "共 11 题。练习页没有提示，请让孩子独立完成后再讲评。",
        "(1)～(4) 是重点：12-30 5○0 x 7 大于 4000 最小填写成 5，应为 8。请看草稿里有没有把填的数代回去算，并试旁边的一个数。",
        "(5)～(8) 是商的最高位：12-30 四题八空全对，是第 1 次独立做对。这次再对，可判断能否转为抽查。",
        "(9)(10) 要写答句，并核对算式里的数和题目是否一致。12-30 货轮题把 140 写成了 160。",
        "(11) 得数对但单位写成「米」时，按单位错记录。",
    ]),
]


def box(c, x, y, w, h):
    c.setStrokeGray(0.6)
    c.setLineWidth(0.6)
    c.setDash(1.2, 1.5)
    c.rect(x, y, w, h)
    c.setDash()
    c.setStrokeGray(0)
    c.setLineWidth(1)


def draw_practice(c):
    put(c, LM, H - 12 * mm, TITLE, 15, bold=True)
    put(c, LM, H - 18 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10)
    c.setStrokeGray(0.6)
    c.line(LM, H - 20 * mm, RM, H - 20 * mm)
    c.setStrokeGray(0)
    y = H - 26 * mm

    y = section(c, y, "一、填空")
    y -= 1 * mm
    top = y + 5 * mm
    for f in FILLS[:4]:
        y = para(c, LM, y, f, width=128 * mm, size=SIZE, lead=8.2 * mm)
    sx = LM + 132 * mm
    sb = y + 6 * mm
    box(c, sx, sb, RM - sx, top - sb)
    c.setFillGray(0.45)
    put(c, sx + 1.5 * mm, top - 3.8 * mm, "(1)～(4) 草稿", 8)
    c.setFillGray(0)
    y -= 1.5 * mm
    top2 = y + 5 * mm
    for f in FILLS[4:]:
        y = para(c, LM, y, f, width=128 * mm, size=SIZE, lead=8.2 * mm)
    sb2 = y + 6 * mm
    box(c, sx, sb2, RM - sx, top2 - sb2)
    c.setFillGray(0.45)
    put(c, sx + 1.5 * mm, top2 - 3.8 * mm, "(5)～(8) 草稿", 8)
    c.setFillGray(0)
    y -= 2 * mm

    y = section(c, y, "二、解决问题")
    bottom = 12 * mm
    n = len(WORDS)
    block = (y - bottom) / n
    for i, s in enumerate(WORDS):
        yy = y - i * block
        end = para(c, LM, yy, s, width=RM - LM, size=SIZE, lead=5.8 * mm)
        ans_y = yy - block + 5.2 * mm
        btop = end - 2.2 * mm
        bb = ans_y + 5.6 * mm
        box(c, LM, bb, RM - LM, btop - bb)
        put(c, LM, ans_y, "答：", SIZE)
        print(f"word {i + 9} box {(btop - bb) / mm:.1f}mm")
    footer(c, 1, TITLE)
    c.showPage()


def draw_answers(c):
    put(c, LM, H - 18 * mm, "家长专用答案页（请勿先发给孩子）", 15, bold=True)
    put(c, LM, H - 25 * mm, TITLE, 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 28 * mm, RM, H - 28 * mm)
    c.setStrokeGray(0)
    y = H - 36 * mm
    for head, items in ANSWERS:
        y = section(c, y, head)
        for s in items:
            body, _, tag = s.partition("　【")
            y = para(c, LM + 3 * mm, y, body, width=RM - LM - 3 * mm, size=11, lead=5.4 * mm)
            if tag:
                c.setFillGray(0.35)
                put(c, LM + 3 * mm, y, "巩固点：" + tag.rstrip("】"), 10)
                c.setFillGray(0)
                y -= 5 * mm
            y -= 0.6 * mm
        y -= 2.5 * mm
    footer(c, 2, TITLE + " 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "巩固练习-2026-12-31-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("巩固练习-2026-12-31-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
