#!/usr/bin/env python3
"""生成「纯计算-2027-01-02」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

练习页不印提示公式或解题提示。
复用 make_day2_review_pdf.py 的字体与 ➗ 图片。
加减乘用 ASCII：+ - x；除号用 U+2797（➗）。

依赖：reportlab
输出：Math/专项练习/纯计算-2027-01-02-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, ROOT, H, W  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

LM = 12 * mm
RM = W - LM
TITLE = "纯计算练习 · 2027-01-02"
SIZE = 13.5

ORAL = [
    "467 + 258",
    "536 + 187",
    "400 - 158",
    "700 - 384",
    "632 - 457",
    "74 x 6",
    "68 x 7",
    "205 x 4",
    f"420 {DIV} 6",
    f"630 {DIV} 7",
    f"50 {DIV} 6",
    "47 x 4",
]

# (题号从 13 起, 被运算数, 运算符, 运算数, 列数)
VERTICAL_ROW1 = [
    ("678", "+", "456", 4),
    ("856", "-", "379", 3),
    ("912", "-", "547", 3),
    ("703", "-", "456", 3),
]
VERTICAL_MUL = [
    ("247", "x", "6", 4),
    ("508", "x", "4", 4),
]
VERTICAL_DIV = [
    ("618", "6"),
    ("625", "7"),
]

ANSWERS = [
    ("一、口算", [
        "(1) 725　　(2) 723　　(3) 242　　(4) 316",
        "(5) 175　　(6) 444　　(7) 476　　(8) 820",
        "(9) 70　　(10) 90　　(11) 8……2　　(12) 188",
        "核对：(1) 725 - 258 = 467；(2) 723 - 187 = 536；(3) 242 + 158 = 400；",
        "(4) 316 + 384 = 700；(5) 175 + 457 = 632。",
        f"(9) 70 x 6 = 420；(10) 90 x 7 = 630；(11) 8 x 6 + 2 = 50。",
    ]),
    ("二、竖式", [
        "(13) 1134　【三位数加，进位到千位】",
        "(14) 477　【连续退位】　加法验算：477 + 379 = 856",
        "(15) 365　【连续退位】　加法验算：365 + 547 = 912",
        "(16) 247　【隔 0 退位；十位 9 - 5 = 4】　加法验算：247 + 456 = 703",
        "(17) 1482　【三位数乘一位数，连续进位】　200 x 6 + 47 x 6 = 1482",
        "(18) 2032　【三位数乘一位数，中间有 0】　500 x 4 + 8 x 4 = 2032",
        f"(19) 103　【竖式除法，商中间有 0】　验算：103 x 6 = 618",
        f"(20) 89……2　【竖式除法，有余数】　验算：89 x 7 + 2 = 625",
    ]),
    ("错点对照", [
        "(3)(4) 口算隔 0 退位：百位忘减 1 会写成 342、416；十位漏减会写成 292、366。",
        "(5) 口算连续退位：十位借走 1 后是 12 - 5 = 7，写成 185 就是十位忘减 1。",
        "(6)(7)(12) 两位数乘一位数进位口算，对应 01-01 的 85 x 4 写成 350。",
        "(8) 中间有 0 的乘法口算，进位要加上。",
        f"(9)(10) 除法口算，对应曾把 350 {DIV} 5 写成 50、540 {DIV} 9 写成 180。",
        "(13) 加法进位，对应曾把 349 + 255 漏进位。",
        "(14)(15) 连续退位竖式，对应 743 - 468 写成 285、825 - 639 写成 196。",
        "(16) 隔 0 退位竖式，对应 702 - 435 三次写成 237。",
        "(17) 乘法进位，对应 408 x 6 写成 2424。",
        f"(19) 除法落位和商中间的 0，对应 816 {DIV} 6 漏位、738 {DIV} 6 末位错。",
    ]),
    ("说明", [
        "共 20 题：口算 12、竖式 8。练习页没有提示，请让孩子独立完成后再讲评。",
        "口算 (11) 和竖式 (20) 有余数，余数要比除数小。",
        "竖式加减做完可用加法或减法回验；除法用乘法加余数回验。",
    ]),
]


def text_width(s: str, size: float) -> float:
    return base.text_width(s, size)


def put(c, x, y, s, size=14, bold=False):
    return base.put(c, x, y, s, size, bold)


def footer(c, page: int, title: str):
    c.setFillGray(0.4)
    put(c, LM, 8 * mm, title, 8)
    r = f"第 {page} 页"
    put(c, RM - text_width(r, 8), 8 * mm, r, 8)
    c.setFillGray(0)


def section(c, y, s):
    put(c, LM, y, s, 13, bold=True)
    return y - 7.2 * mm


def vaddsub_mul(c, x, top, label, a, op, b, ncols, cw=10.4 * mm, ch=11.2 * mm, carry=6.6 * mm):
    """加减乘大空格竖式。返回占用高度。"""
    put(c, x, top - 4.4 * mm, f"{label}  {a} {op} {b}", 12, bold=True)
    gx = x + 7.2 * mm
    gtop = top - 7 * mm
    c.setLineWidth(0.5)
    c.setStrokeGray(0.5)
    c.setDash(1.5, 1.5)
    for i in range(ncols):
        c.rect(gx + i * cw, gtop - carry, cw, carry)
    c.setDash()
    rows = 3
    for r in range(rows):
        for i in range(ncols):
            c.rect(gx + i * cw, gtop - carry - (r + 1) * ch, cw, ch)
    c.setStrokeGray(0)
    c.setLineWidth(1.25)
    line_y = gtop - carry - 2 * ch
    c.line(gx - 7 * mm, line_y, gx + ncols * cw, line_y)
    c.setLineWidth(1)
    put(c, gx - 5.8 * mm, line_y + 2.9 * mm, op, 17, bold=True)

    def write_num(num, row):
        yy = gtop - carry - (row + 1) * ch + 3.1 * mm
        for k, d in enumerate(reversed(num)):
            col = ncols - 1 - k
            put(c, gx + col * cw + 3.1 * mm, yy, d, 17)

    write_num(a, 0)
    write_num(b, 1)
    return 7 * mm + carry + rows * ch


def vdiv(c, x, top, label, dividend, divisor):
    """除法大空格竖式。返回占用高度。"""
    cw, ch = 11.2 * mm, 10.2 * mm
    put(c, x, top - 4.4 * mm, f"{label}  {dividend} {DIV} {divisor}", 12, bold=True)
    gx = x + 16 * mm
    gtop = top - 7 * mm
    rows = 6
    c.setLineWidth(0.5)
    c.setStrokeGray(0.5)
    c.setDash(1.5, 1.5)
    for r in range(rows):
        for i in range(3):
            c.rect(gx + i * cw, gtop - (r + 1) * ch, cw, ch)
    c.setDash()
    c.setStrokeGray(0)
    c.setLineWidth(1.3)
    bar = gtop - ch
    c.line(gx - 1.2 * mm, bar, gx + 3 * cw, bar)
    c.line(gx - 1.2 * mm, bar, gx - 3.6 * mm, bar - ch)
    c.setLineWidth(1)
    put(c, gx - 9.2 * mm, bar - ch + 2.9 * mm, divisor, 17)
    for i, d in enumerate(dividend):
        put(c, gx + i * cw + 3.4 * mm, bar - ch + 2.9 * mm, d, 17)
    return 7 * mm + rows * ch


def draw_practice(c):
    put(c, LM, H - 12 * mm, TITLE, 16, bold=True)
    put(c, LM, H - 18 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10.5)
    c.setStrokeGray(0.6)
    c.line(LM, H - 20.5 * mm, RM, H - 20.5 * mm)
    c.setStrokeGray(0)
    y = H - 27.5 * mm

    y = section(c, y, "一、口算")
    col_w = (RM - LM) / 3
    blank_w = 18 * mm
    for i, expr in enumerate(ORAL):
        col = i % 3
        row = i // 3
        xx = LM + col * col_w
        yy = y - row * 10.4 * mm
        end = put(c, xx, yy, f"({i + 1}) {expr} = ", SIZE)
        c.setStrokeGray(0.15)
        c.setLineWidth(0.8)
        c.line(end + 0.6 * mm, yy - 0.6 * mm, end + blank_w, yy - 0.6 * mm)
        c.setStrokeGray(0)
        c.setLineWidth(1)
    y -= 4 * 10.4 * mm + 2.2 * mm

    y = section(c, y, "二、竖式计算")
    top = y + 3.5 * mm
    col4 = (RM - LM) / 4
    h1 = 0
    for i, (a, op, b, ncols) in enumerate(VERTICAL_ROW1):
        h1 = vaddsub_mul(
            c, LM + i * col4, top, f"({13 + i})", a, op, b, ncols,
            cw=8.8 * mm, ch=10.6 * mm, carry=6.2 * mm,
        )
    y = top - h1 - 7.5 * mm

    top = y + 3.5 * mm
    col2 = (RM - LM) / 2
    h2 = 0
    for i, (a, op, b, ncols) in enumerate(VERTICAL_MUL):
        h2 = vaddsub_mul(c, LM + i * col2 + 10 * mm, top, f"({17 + i})", a, op, b, ncols)
    y = top - h2 - 7.5 * mm

    top = y + 3.5 * mm
    h3 = 0
    for i, (dividend, divisor) in enumerate(VERTICAL_DIV):
        h3 = vdiv(c, LM + i * col2 + 8 * mm, top, f"({19 + i})", dividend, divisor)
    y = top - h3
    print(f"practice bottom at {y / mm:.1f}mm")
    footer(c, 1, TITLE)
    c.showPage()


def draw_answers(c):
    put(c, LM, H - 16 * mm, "家长专用答案页（请勿先发给孩子）", 15, bold=True)
    put(c, LM, H - 23 * mm, TITLE, 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 26 * mm, RM, H - 26 * mm)
    c.setStrokeGray(0)
    y = H - 34 * mm
    for head, items in ANSWERS:
        y = section(c, y, head)
        for s in items:
            put(c, LM + 2 * mm, y, s, 10.5)
            y -= 6.1 * mm
        y -= 2.2 * mm
    print(f"answers end at {y / mm:.1f}mm")
    footer(c, 2, TITLE + " 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "纯计算-2027-01-02-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("纯计算-2027-01-02-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
