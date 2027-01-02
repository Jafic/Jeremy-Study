#!/usr/bin/env python3
"""生成「纯计算-2027-01-02」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

练习页不印提示公式或解题提示。
竖式只印横式，格子留空，数字由孩子自己抄。加减竖式第二行左侧印 + 和 -。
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
SIZE = 13

ORAL = [
    "467 + 258",
    "400 - 158",
    "632 - 457",
    "74 x 6",
    "68 x 7",
    "205 x 4",
    f"420 {DIV} 6",
    f"630 {DIV} 7",
    f"50 {DIV} 6",
]

# 竖式：只用于印横式和决定格子列数，格子里不印数字。
VERTICAL = [
    ("678", "+", "456", 4, "arith"),
    ("534", "+", "287", 4, "arith"),
    ("856", "-", "379", 3, "arith"),
    ("912", "-", "547", 3, "arith"),
    ("834", "-", "467", 3, "arith"),
    ("703", "-", "456", 3, "arith"),
    ("800", "-", "365", 3, "arith"),
    ("247", "x", "6", 4, "arith"),
    ("508", "x", "4", 4, "arith"),
    ("376", "x", "5", 4, "arith"),
    ("618", DIV, "6", 3, "div"),
    ("735", DIV, "7", 3, "div"),
    ("625", DIV, "7", 3, "div"),
]

ANSWERS = [
    ("一、口算", [
        "(1) 725　　(2) 242　　(3) 175",
        "(4) 444　　(5) 476　　(6) 820",
        "(7) 70　　(8) 90　　(9) 8……2",
        "核对：(1) 725 - 258 = 467；(2) 242 + 158 = 400；(3) 175 + 457 = 632。",
        f"(7) 70 x 6 = 420；(8) 90 x 7 = 630；(9) 8 x 6 + 2 = 50。",
    ]),
    ("二、竖式", [
        "(10) 1134　(11) 821　【三位数加，连续进位】",
        "(12) 477　(13) 365　(14) 367　【连续退位】",
        "(15) 247　(16) 435　【隔 0 退位】",
        "(17) 1482　(18) 2032　(19) 1880　【三位数乘一位数】",
        f"(20) 103　(21) 105　【商中间有 0】　(22) 89……2　【有余数】",
        "验算：(10) 1134 - 456 = 678；(11) 821 - 287 = 534；",
        "(12) 477 + 379 = 856；(13) 365 + 547 = 912；(14) 367 + 467 = 834；",
        "(15) 247 + 456 = 703；(16) 435 + 365 = 800；",
        "(17) 200 x 6 + 47 x 6 = 1482；(18) 500 x 4 + 8 x 4 = 2032；",
        "(19) 300 x 5 + 76 x 5 = 1880；",
        f"(20) 103 x 6 = 618；(21) 105 x 7 = 735；(22) 89 x 7 + 2 = 625。",
    ]),
    ("错点对照", [
        "(2) 口算隔 0 退位：百位忘减 1 会写成 342；十位漏减会写成 292。",
        "(3) 口算连续退位：十位借走 1 后是 12 - 5 = 7，写成 185 就是十位忘减 1。",
        "(4)(5) 两位数乘一位数进位口算，对应 01-01 的 85 x 4 写成 350。",
        "(6) 中间有 0 的乘法口算，进位要加上。",
        f"(7)(8) 除法口算，对应曾把 350 {DIV} 5 写成 50、540 {DIV} 9 写成 180。",
        "(10)(11) 加法进位，对应曾把 349 + 255 漏进位。",
        "(12)(13)(14) 连续退位竖式，对应 743 - 468 写成 285、825 - 639 写成 196。",
        "(15)(16) 隔 0 退位竖式，对应 702 - 435 三次写成 237。",
        "(17)(19) 乘法进位，对应 408 x 6 写成 2424。",
        f"(20)(21) 除法落位和商中间的 0，对应 816 {DIV} 6 漏位、738 {DIV} 6 末位错。",
    ]),
    ("说明", [
        "共 22 题：口算 9、竖式 13。练习页没有提示，请让孩子独立完成后再讲评。",
        "竖式格子是空的，先核对孩子抄的数字和横式是否一致，再看得数。",
        "口算 (9) 和竖式 (22) 有余数，余数要比除数小。",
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
    return y - 6.6 * mm


def expr_of(a, op, b):
    return f"{a} {op} {b}"


def vempty_arith(c, x, top, label, a, op, b, ncols):
    """加减乘空竖式：只印横式，格子不印数字。返回占用高度。"""
    cw, ch, carry = 9.3 * mm, 10.4 * mm, 6.0 * mm
    put(c, x, top - 4.0 * mm, f"{label}  {expr_of(a, op, b)}", 11.5, bold=True)
    gx = x + 6.4 * mm
    gtop = top - 6.2 * mm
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
    c.setLineWidth(1.2)
    line_y = gtop - carry - 2 * ch
    c.line(gx - 5.6 * mm, line_y, gx + ncols * cw, line_y)
    c.setLineWidth(1)
    if op in ("+", "-"):
        # 加减竖式：第二行左侧印运算符号，数字仍留空。
        put(c, gx - 5.2 * mm, line_y + 2.8 * mm, op, 16, bold=True)
    return 6.2 * mm + carry + rows * ch


def vempty_div(c, x, top, label, dividend, divisor):
    """除法空竖式：只印横式，格子不印数字。返回占用高度。"""
    cw, ch = 10.0 * mm, 9.2 * mm
    put(c, x, top - 4.0 * mm, f"{label}  {dividend} {DIV} {divisor}", 11.5, bold=True)
    gx = x + 8.5 * mm
    gtop = top - 6.2 * mm
    rows = 6
    c.setLineWidth(0.5)
    c.setStrokeGray(0.5)
    c.setDash(1.5, 1.5)
    for r in range(rows):
        for i in range(3):
            c.rect(gx + i * cw, gtop - (r + 1) * ch, cw, ch)
    c.setDash()
    c.setStrokeGray(0)
    c.setLineWidth(1.25)
    bar = gtop - ch
    c.line(gx - 0.8 * mm, bar, gx + 3 * cw, bar)
    c.line(gx - 0.8 * mm, bar, gx - 2.8 * mm, bar - ch)
    c.setLineWidth(1)
    return 6.2 * mm + rows * ch


def draw_practice(c):
    put(c, LM, H - 11.5 * mm, TITLE, 16, bold=True)
    put(c, LM, H - 17 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10.5)
    c.setStrokeGray(0.6)
    c.line(LM, H - 19.2 * mm, RM, H - 19.2 * mm)
    c.setStrokeGray(0)
    y = H - 25.5 * mm

    y = section(c, y, "一、口算")
    col_w = (RM - LM) / 3
    blank_w = 16 * mm
    for i, expr in enumerate(ORAL):
        col = i % 3
        row = i // 3
        xx = LM + col * col_w
        yy = y - row * 9.2 * mm
        end = put(c, xx, yy, f"({i + 1}) {expr} = ", SIZE)
        c.setStrokeGray(0.15)
        c.setLineWidth(0.8)
        c.line(end + 0.6 * mm, yy - 0.6 * mm, end + blank_w, yy - 0.6 * mm)
        c.setStrokeGray(0)
        c.setLineWidth(1)
    y -= 3 * 9.2 * mm + 1.6 * mm

    y = section(c, y, "二、竖式计算")
    cols = 4
    col_w = (RM - LM) / cols
    # 13 道竖式：前 12 道 4 列 x 3 行，最后 1 道除法单独一行会浪费；改成 4+4+5 不行。
    # 用 4 列：第 1 行 4 道，第 2 行 4 道，第 3 行 4 道，第 4 行 1 道。
    # 为保持 1 页，第 3、4 行里除法与加减乘分行。
    arith = [v for v in VERTICAL if v[4] == "arith"]
    divs = [v for v in VERTICAL if v[4] == "div"]

    def draw_row(items, start_no, top, kind):
        h = 0
        n = len(items)
        width = (RM - LM) / n
        for i, item in enumerate(items):
            a, op, b, ncols, _k = item
            x = LM + i * width
            no = start_no + i
            if kind == "div":
                h = vempty_div(c, x, top, f"({no})", a, b)
            else:
                h = vempty_arith(c, x, top, f"({no})", a, op, b, ncols)
        return h

    top = y + 3.2 * mm
    h = draw_row(arith[:4], 10, top, "arith")
    y = top - h - 6.0 * mm
    top = y + 3.2 * mm
    h = draw_row(arith[4:8], 14, top, "arith")
    y = top - h - 6.0 * mm
    top = y + 3.2 * mm
    # 第 3 行：2 道乘法 + 后面接除法会高度不同。乘法先单独，除法下一行。
    h = draw_row(arith[8:], 18, top, "arith")
    y = top - h - 6.0 * mm
    top = y + 3.2 * mm
    h = draw_row(divs, 20, top, "div")
    y = top - h
    print(f"practice bottom at {y / mm:.1f}mm")
    if y < 12 * mm:
        raise SystemExit(f"practice overflow: bottom {y / mm:.1f}mm")
    footer(c, 1, TITLE)
    c.showPage()


def draw_answers(c):
    put(c, LM, H - 15 * mm, "家长专用答案页（请勿先发给孩子）", 15, bold=True)
    put(c, LM, H - 21.5 * mm, TITLE, 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 24 * mm, RM, H - 24 * mm)
    c.setStrokeGray(0)
    y = H - 31 * mm
    for head, items in ANSWERS:
        y = section(c, y, head)
        for s in items:
            put(c, LM + 2 * mm, y, s, 10)
            y -= 5.5 * mm
        y -= 1.6 * mm
    print(f"answers end at {y / mm:.1f}mm")
    if y < 12 * mm:
        raise SystemExit(f"answers overflow: bottom {y / mm:.1f}mm")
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
