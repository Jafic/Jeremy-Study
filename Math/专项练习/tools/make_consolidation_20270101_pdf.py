#!/usr/bin/env python3
"""生成「巩固练习-2027-01-01」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

练习页不印提示公式或解题提示。
复用 make_mastery_review_pdf.py 的排版工具。
加减乘用 ASCII：+ - x；除号用 U+2797（➗）。

依赖：reportlab
输出：Math/专项练习/巩固练习-2027-01-01-打印版.pdf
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

TITLE = "巩固练习 · 2027-01-01"
SIZE = 12
BLANK = "(      )"

ORAL = ["300 - 165", "600 - 238", "83 - 47", "800 - 529"]
ORAL_X = [0, 49.5, 99, 141.5]
COLUMN = [("903", "538"), ("743", "468"), ("600", "274"), ("840", "470")]

FILLS_A = [
    f"(9) 2○0 x 8 的积大于 2000，○里最小填 {BLANK}。",
    f"(10) 7○0 x 6 的积大于 4700，○里最小填 {BLANK}。",
    f"(11) 8○0 x 4 的积小于 3500，○里最大填 {BLANK}。",
    f"(12) 3○0 x 7 的积大于 2300，○里最小填 {BLANK}。",
]
FILLS_B = [
    f"(13) 5○○ {DIV} 7，商的最高位上的数字最大是 {BLANK}，最小是 {BLANK}。",
    f"(14) ○27 x 6 的积是三位数，○里最大填 {BLANK}；",
    f"        ○43 x 2 的积是四位数，○里最小填 {BLANK}。",
    f"(15) ○32 {DIV} 6，要使商的中间有 0，○里可以填 {BLANK}。",
    f"(16) 7○3 {DIV} 9，要使商的末尾有 0，○里可以填 {BLANK}。",
    f"(17) 397 x 5 的积 {BLANK} 2000，括号里填 >、< 或 =。",
    f"(18) 计算 804 - 356，借完后十位上剩 {BLANK}，十位相减后得 {BLANK}。",
]

WORDS = [
    "(19) 农场收获了 924 千克土豆。农场计划每天运走 154 千克土豆，实际只用了 4 天就把这些土豆全部运走了。实际每天比计划多运走多少千克？",
    "(20) 学校图书馆里有 7 个书架，这些书架上一共摆放了 413 本图书。平均每个书架上约有 60 本图书吗？",
    "(21) 服装厂里有 5 名工人，他们 8 天一共缝制了 360 件衬衫。平均 1 名工人 1 天能缝制多少件衬衫？",
    "(22) 一辆客车从东城开往西城，每小时行驶 85 千米。行驶 4 小时后，客车距离东、西两城的中点还有 35 千米。东城和西城相距多少千米？",
]

ANSWERS = [
    ("一、计算", [
        "(1) 300 - 165 = 135　(2) 600 - 238 = 362　(3) 83 - 47 = 36　(4) 800 - 529 = 271　【口算退位】",
        "　　百位忘减 1 会写成 (1) 235、(2) 462、(4) 371；十位漏减会写成 (1) 195、(2) 392、(4) 291。",
        "(5) 903 - 538 = 365　【隔 0 退位；9 - 3 = 6，不是 3】",
        "(6) 743 - 468 = 275　【连续退位】",
        "(7) 600 - 274 = 326　【隔 0 退位，个位、十位都是 0】",
        "(8) 840 - 470 = 370　【减法想成乘法口诀；14 - 7 = 7，不是 2】",
    ]),
    ("二、填空", [
        "(9) 6：260 x 8 = 2080（填 5 得 2000，没有大于 2000）。　【大于某数，最小填几】",
        "(10) 9：790 x 6 = 4740（填 8 得 4680，不够）。　【大于某数，最小填几】",
        "(11) 7：870 x 4 = 3480（填 8 得 3520，超过了）。　【小于某数，最大填几】",
        "(12) 3：330 x 7 = 2310（填 2 得 2240，不够）。　【大于某数，最小填几】",
        f"(13) 最大 8，最小 7：59 {DIV} 7 = 8 余 3；50 {DIV} 7 = 7 余 1。　【商的最高位】",
        "(14) 1 和 5：127 x 6 = 762（填 2 得 1362）；543 x 2 = 1086（填 4 得 886）。　【积的位数】",
        f"(15) 6：632 {DIV} 6 = 105 余 2。　【商中间有 0】",
        f"(16) 2：723 {DIV} 9 = 80 余 3。　【商末尾有 0】",
        "(17) <：397 比 400 小，400 x 5 = 2000；397 x 5 = 1985。　【积和整千数比大小】",
        "(18) 9 和 4：借完后十位剩 9，9 - 5 = 4；804 - 356 = 448。　【借完后十位剩几】",
    ]),
    ("三、解决问题", [
        f"(19) 924 {DIV} 4 = 231（千克），231 - 154 = 77（千克）。答：实际每天比计划多运走 77 千克。　【计划与实际比较；算式写对数】",
        f"(20) 413 {DIV} 7 = 59（本），59 接近 60。答：是，平均每个书架上约有 60 本图书。　【看清「约」】",
        f"(21) 360 {DIV} 5 {DIV} 8 = 9（件）。答：平均 1 名工人 1 天能缝制 9 件衬衫。　【连除两次】",
        "(22) 85 x 4 = 340（千米），340 + 35 = 375（千米），375 x 2 = 750（千米）。答：东城和西城相距 750 千米。　【中点题】",
    ]),
    ("说明", [
        "共 22 题。练习页没有提示，请让孩子独立完成后再讲评。",
        "(9)(10)(12) 是重点，12-30、12-31 同型连错两天。请看草稿里有没有把填的数代回去算，并试旁边的一个数。",
        "解决问题要核对算式里的数和题目是否一致，并看有没有写答句、单位对不对。",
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


def vsub(c, x, top, label, a, b):
    """大空格竖式减法，格子比 make_mastery_review_pdf.vsub 更大。返回占用高度。"""
    cw, ch, carry = 10 * mm, 9.5 * mm, 6 * mm
    n = 3
    put(c, x, top - 4 * mm, label, 11)
    gx = x + 13 * mm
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
    line = top - carry - 2 * ch
    c.line(gx - 7 * mm, line, gx + n * cw, line)
    c.setLineWidth(1)
    put(c, gx - 5.5 * mm, line + 2.8 * mm, "-", 17, bold=True)
    for r, num in enumerate((a, b)):
        for i, d in enumerate(num):
            put(c, gx + i * cw + 3.2 * mm, top - carry - (r + 1) * ch + 2.7 * mm, d, 16)
    return carry + 3 * ch


def fill_block(c, y, items, label):
    """左边题目，右边一个草稿框。"""
    top = y + 5 * mm
    for s in items:
        y = para(c, LM, y, s, width=140 * mm, size=SIZE, lead=7.4 * mm)
    sx = LM + 137 * mm
    bottom = y + 5.2 * mm
    box(c, sx, bottom, RM - sx, top - bottom)
    c.setFillGray(0.45)
    put(c, sx + 1.5 * mm, top - 3.8 * mm, label, 8)
    c.setFillGray(0)
    return y - 1 * mm


def draw_practice(c):
    put(c, LM, H - 11 * mm, TITLE, 15, bold=True)
    put(c, LM, H - 16.5 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10)
    c.setStrokeGray(0.6)
    c.line(LM, H - 18.5 * mm, RM, H - 18.5 * mm)
    c.setStrokeGray(0)
    y = H - 24 * mm

    y = section(c, y, "一、计算")
    col = (RM - LM) / 4
    for i, e in enumerate(ORAL):
        put(c, LM + ORAL_X[i] * mm, y, f"({i + 1}) {e} = _____", SIZE)
    y -= 4 * mm
    for i, (a, b) in enumerate(COLUMN):
        h = vsub(c, LM + i * col, y, f"({i + 5})", a, b)
    y -= h + 6.5 * mm

    y = section(c, y, "二、填空")
    y = fill_block(c, y, FILLS_A, "(9)～(12) 草稿")
    y = fill_block(c, y, FILLS_B, "(13)～(18) 草稿")

    y = section(c, y, "三、解决问题（每题都要写答句）")
    gap = 7 * mm
    cw = (RM - LM - gap) / 2
    block = (y - 9 * mm) / 2
    for i, s in enumerate(WORDS):
        xx = LM + (i % 2) * (cw + gap)
        yy = y - (i // 2) * block
        end = para(c, xx, yy, s, width=cw, size=11.5, lead=5.4 * mm)
        ans_y = yy - block + 7 * mm
        btop = end + 3.2 * mm
        bb = ans_y + 5.5 * mm
        box(c, xx, bb, cw, btop - bb)
        put(c, xx, ans_y, "答：", SIZE)
        print(f"word {i + 19} box {(btop - bb) / mm:.1f}mm")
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
            y = para(c, LM + 3 * mm, y, s, width=RM - LM - 3 * mm, size=10.5, lead=5.4 * mm)
            y -= 0.8 * mm
        y -= 2.5 * mm
    print(f"answers end at {y / mm:.1f}mm")
    footer(c, 2, TITLE + " 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "巩固练习-2027-01-01-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("巩固练习-2027-01-01-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
