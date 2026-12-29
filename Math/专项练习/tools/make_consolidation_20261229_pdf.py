#!/usr/bin/env python3
"""生成「巩固练习-2026-12-29」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

练习页不印提示公式或解题提示。
复用 make_mastery_review_pdf.py 的排版工具。
加减乘用 ASCII：+ - x；除号用 U+2797（➗）。

依赖：reportlab
输出：Math/专项练习/巩固练习-2026-12-29-打印版.pdf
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

TITLE = "巩固练习 · 2026-12-29"
SIZE = 12
BLANK = "(      )"

FILLS = [
    f"(1) 5○○ {DIV} 8，商的最高位上的数字最小是 {BLANK}，最大是 {BLANK}。",
    f"(2) 2○○ {DIV} 5，商的最高位上的数字最大是 {BLANK}，最小是 {BLANK}。",
    f"(3) 2○○ {DIV} 3，商的最高位上的数字最小是 {BLANK}，最大是 {BLANK}。",
    f"(4) 6○○ {DIV} 7，商的最高位上的数字最大是 {BLANK}，最小是 {BLANK}。",
    f"(5) ○23 x 3 的积是三位数，○里最大填 {BLANK}；○52 x 5 的积是四位数，○里最小填 {BLANK}。",
    f"(6) 5○0 x 7 的积大于 4000，○里最小填 {BLANK}；3○0 x 6 的积小于 2100，○里最大填 {BLANK}。",
    f"(7) ○36 {DIV} 8，要使商的中间有 0，○里可以填 {BLANK}。",
    f"(8) 6○4 {DIV} 8，要使商的末尾有 0，○里可以填 {BLANK}。",
]

VERTICALS = [("(9)", "486", "9"), ("(10)", "423", "7")]

WORDS = [
    "(11) 一艘货轮要从甲港开往乙港，两港之间的航程是 936 千米。货轮计划每天航行 140 千米，实际只用了 6 天就到达了乙港。实际每天比计划多航行多少千米？",
    "(12) 学校图书馆新买来 216 本故事书。管理员计划每个书架上放 9 本故事书，实际一共放了 20 个书架。实际比计划少用了多少个书架？",
    "(13) 一个修路队要修一条长 735 米的小路。修路队计划每天修 90 米，实际只用了 7 天就把这条小路全部修完了。实际每天比计划多修多少米？",
    "(14) 花店运来 168 枝玫瑰花。店员计划每束花用 8 枝玫瑰花，实际一共扎成了 18 束花。实际比计划少扎了多少束花？",
]

ANSWERS = [
    ("一、填空", [
        f"(1) 最小 6，最大 7：50 {DIV} 8 = 6 余 2；59 {DIV} 8 = 7 余 3。　【商的最高位】",
        f"(2) 最大 5，最小 4：29 {DIV} 5 = 5 余 4；20 {DIV} 5 = 4。　【商的最高位】",
        f"(3) 最小 6，最大 9：20 {DIV} 3 = 6 余 2；29 {DIV} 3 = 9 余 2。　【商的最高位】",
        f"(4) 最大 9，最小 8：69 {DIV} 7 = 9 余 6；60 {DIV} 7 = 8 余 4。　【商的最高位】",
        "(5) 3 和 2：323 x 3 = 969（填 4 得 1269）；252 x 5 = 1260（填 1 得 760）。　【积的位数】",
        "(6) 8 和 4：580 x 7 = 4060（填 7 得 3990）；340 x 6 = 2040（填 5 得 2100）。　【○里最大最小填】",
        f"(7) 8：836 {DIV} 8 = 104 余 4。　【商中间有 0】",
        f"(8) 4：644 {DIV} 8 = 80 余 4。　【商末尾有 0】",
    ]),
    ("二、用竖式计算", [
        f"(9) 486 {DIV} 9 = 54，验算 54 x 9 = 486。商的最高位写在十位上。　【商的最高位】",
        f"(10) 423 {DIV} 7 = 60 余 3，验算 60 x 7 + 3 = 423。　【商末尾有 0】",
    ]),
    ("三、解决问题", [
        f"(11) 936 {DIV} 6 = 156（千米），156 - 140 = 16（千米）。答：实际每天比计划多航行 16 千米。　【食用油题同类；答案单位用千米】",
        f"(12) 216 {DIV} 9 = 24（个），24 - 20 = 4（个）。答：实际比计划少用了 4 个书架。　【苹果果篮题同类】",
        f"(13) 735 {DIV} 7 = 105（米），105 - 90 = 15（米）。答：实际每天比计划多修 15 米。　【食用油题同类】",
        f"(14) 168 {DIV} 8 = 21（束），21 - 18 = 3（束）。答：实际比计划少扎了 3 束花。　【苹果果篮题同类】",
    ]),
    ("说明", [
        "共 14 题。练习页没有提示，请让孩子独立完成后再讲评。",
        f"(1)～(4) 是重点：12-29 独立做 3○○ {DIV} 6 时两空都错。请看草稿里有没有最小和最大两个试算。",
        "(11) 得数对但单位写成「米」时，按单位错记录。",
    ]),
]


def vdiv(c, x, top, label, dividend, divisor):
    """大空格除法竖式。返回占用高度。"""
    cw, ch = 10 * mm, 8 * mm
    put(c, x, top - 4 * mm, f"{label} {dividend} {DIV} {divisor}", SIZE)
    gx = x + 12 * mm
    gtop = top - 6.5 * mm
    rows = 5
    c.setLineWidth(0.5)
    c.setStrokeGray(0.55)
    c.setDash(1.5, 1.5)
    for r in range(rows):
        for i in range(3):
            c.rect(gx + i * cw, gtop - (r + 1) * ch, cw, ch)
    c.setDash()
    c.setStrokeGray(0)
    c.setLineWidth(1.3)
    bar = gtop - ch
    c.line(gx, bar, gx + 3 * cw, bar)
    c.line(gx, bar, gx - 1.2 * mm, bar - ch)
    c.setLineWidth(1)
    put(c, gx - 7 * mm, bar - ch + 2 * mm, divisor, 15)
    for i, d in enumerate(dividend):
        put(c, gx + i * cw + 3.3 * mm, bar - ch + 2 * mm, d, 15)
    vx = gx + 3 * cw + 6 * mm
    put(c, vx, gtop - 4 * mm, "验算：", 11)
    c.setStrokeGray(0.6)
    c.setDash(1.2, 1.5)
    c.rect(vx, gtop - rows * ch, 36 * mm, rows * ch - 6 * mm)
    c.setDash()
    c.setStrokeGray(0)
    return 6.5 * mm + rows * ch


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
        y = para(c, LM, y, f, width=128 * mm, size=SIZE, lead=8 * mm)
    sx = LM + 132 * mm
    sb = y + 6 * mm
    box(c, sx, sb, RM - sx, top - sb)
    c.setFillGray(0.45)
    put(c, sx + 1.5 * mm, top - 3.8 * mm, "(1)～(4) 草稿", 8)
    c.setFillGray(0)
    y -= 1 * mm
    for f in FILLS[4:]:
        y = para(c, LM, y, f, size=SIZE, lead=7.8 * mm)
    y -= 0.5 * mm

    y = section(c, y, "二、用竖式计算")
    top = y + 4 * mm
    colw = (RM - LM) / 2
    for k, (label, a, b) in enumerate(VERTICALS):
        h = vdiv(c, LM + k * colw, top, label, a, b)
    y = top - h - 7 * mm

    y = section(c, y, "三、解决问题")
    gap = 8 * mm
    cw = (RM - LM - gap) / 2
    bottom = 12 * mm
    block = (y - bottom + 6 * mm) / 2
    for r in range(2):
        yy = y - r * block
        row = WORDS[r * 2:r * 2 + 2]
        ends = [para(c, LM + k * (cw + gap), yy, s, width=cw, size=SIZE, lead=5.6 * mm) for k, s in enumerate(row)]
        btop = min(ends) + 3 * mm
        bb = yy - block + 6 * mm
        for k in range(2):
            box(c, LM + k * (cw + gap), bb, cw, btop - bb)
        print(f"word box {(btop - bb) / mm:.1f}mm")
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
            y = para(c, LM + 3 * mm, y, body, width=RM - LM - 3 * mm, size=11, lead=5.6 * mm)
            if tag:
                c.setFillGray(0.35)
                put(c, LM + 3 * mm, y, "巩固点：" + tag.rstrip("】"), 10)
                c.setFillGray(0)
                y -= 5 * mm
            y -= 1 * mm
        y -= 3 * mm
    footer(c, 2, TITLE + " 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "巩固练习-2026-12-29-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("巩固练习-2026-12-29-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
