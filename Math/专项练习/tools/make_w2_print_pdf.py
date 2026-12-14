#!/usr/bin/env python3
"""生成「冲90-第2周」A4 打印 PDF（封面 + Day1–5 练习页 + 家长答案页）。

重点：除法口算/比大小/竖式落位；解决问题轮换（人数、往返、重叠、壶差倍、等量代换）。
复用 make_day2_review_pdf.py 的字体、➗ 图片嵌入（assets/divide_u2797.png）。
卷面除号一律为 U+2797（➗）。竖式除法用偏大空白框。
解决问题作答虚线行距明显加大（约 8～16mm），便于三年级手写列式。

依赖：reportlab
输出：Math/专项练习/冲90-第2周-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, LM, ROOT, W, H, footer, put, section, text_width  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

RM = W - LM
FOOT = "冲90 第2周"


def tip_box(c, y: float, line1: str, line2: str | None = None) -> float:
    box_h = 11 * mm if line2 else 7.5 * mm
    c.setFillGray(0.93)
    c.rect(LM, y - box_h + 2.5 * mm, W - 2 * LM, box_h, fill=1, stroke=0)
    c.setFillGray(0)
    put(c, LM + 2 * mm, y, line1, 10.5, bold=True)
    if line2:
        y -= 5 * mm
        put(c, LM + 2 * mm, y, line2, 10.5, bold=True)
        return y - 6.5 * mm
    return y - 6 * mm


def dgrid(c, x: float, y_top: float, label: str, dividend: str, divisor: str, box_w: float, box_h: float) -> float:
    """大空格除法竖式框。返回占用高度。"""
    put(c, x, y_top - 3.5 * mm, label, 11, bold=True)
    put(c, x + 12 * mm, y_top - 3.5 * mm, f"{dividend} {DIV} {divisor}", 12.5)
    put(c, x + 44 * mm, y_top - 3.5 * mm, "验算：________", 9.5)
    top = y_top - 6 * mm
    c.setStrokeGray(0.45)
    c.setLineWidth(0.8)
    c.rect(x, top - box_h, box_w, box_h)
    c.setStrokeGray(0.55)
    c.setLineWidth(0.6)
    inner_x = x + 3 * mm
    bar_y = top - 7.5 * mm
    put(c, inner_x, bar_y - 1 * mm, divisor, 14)
    c.line(inner_x + 6 * mm, bar_y + 2 * mm, inner_x + 6 * mm, bar_y - 10 * mm)
    c.line(inner_x + 6 * mm, bar_y + 2 * mm, inner_x + box_w - 6 * mm, bar_y + 2 * mm)
    put(c, inner_x + 8 * mm, bar_y - 1 * mm, dividend, 14)
    c.setStrokeGray(0)
    c.setLineWidth(1)
    return 6 * mm + box_h


def oral_row(c, y: float, items: list[tuple[int, str]], col_w: float = 60 * mm) -> float:
    for i, (n, expr) in enumerate(items):
        x = LM + i * col_w
        put(c, x, y, f"({n})", 10)
        put(c, x + 8 * mm, y, f"{expr} = ______", 12.5)
    return y - 7.2 * mm


def dash_line(c, y: float, step: float = 9 * mm) -> float:
    """作答虚线；默认行距约 9mm，便于三年级手写列式。"""
    c.setStrokeGray(0.55)
    c.setDash(1.2, 1.2)
    c.line(LM + 3 * mm, y + 1.2 * mm, RM - 2 * mm, y + 1.2 * mm)
    c.setDash()
    c.setStrokeGray(0)
    return y - step


def answer_block(c, y: float, n: int = 3, step: float = 9 * mm) -> float:
    """连续 n 条作答虚线。"""
    for _ in range(n):
        y = dash_line(c, y, step)
    return y


def day_header(c, title: str, focus: str) -> float:
    put(c, LM, H - 12 * mm, title, 15, bold=True)
    put(c, LM, H - 17.5 * mm, focus, 9.5)
    put(c, LM, H - 23 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10)
    c.setStrokeGray(0.6)
    c.line(LM, H - 25.5 * mm, RM, H - 25.5 * mm)
    c.setStrokeGray(0)
    return H - 30 * mm


def wrap_put(c, y: float, body: str, size: float = 10.5, indent: float = 3 * mm) -> float:
    cur = ""
    for ch in body:
        if text_width(cur + ch, size) > (W - 2 * LM - 4 * mm):
            put(c, LM + indent, y, cur, size)
            y -= 5.2 * mm
            cur = ch
        else:
            cur += ch
    if cur:
        put(c, LM + indent, y, cur, size)
        y -= 5.2 * mm
    return y


def draw_cover(c):
    put(c, LM, H - 35 * mm, "冲 90 · 第 2 周专项练习", 20, bold=True)
    put(c, LM, H - 45 * mm, "A4 打印版 · 每天练习 1 页 · 答案页分开", 12)
    put(c, LM, H - 53 * mm, "苏教版三年级上册 · 除法竖式 + 解决问题轮换", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 58 * mm, RM, H - 58 * mm)
    c.setStrokeGray(0)
    y = H - 68 * mm
    put(c, LM, y, "打印建议", 13, bold=True)
    y -= 8 * mm
    tips = [
        "1. 打印练习页（第 2–6 页）。答案页（最后）单独打印或先不发给孩子。",
        "2. 建议单面打印；竖式与应用题作答空格均已放大，便于手写与验算。",
        "3. 每天约 15～20 分钟：口算 → 竖式 → 比大小/填空 → 解决问题。",
        "4. 竖式除法：商写满每一位；验算 商×除数(+余数)=被除数。",
        "5. 错题旁写错因：漏位 / 人数漏算 / 往返未×2 / 重叠反了 / 壶只减1杯 / 桥断了。",
        "6. 本周解决问题轮换：人数、往返、重叠/捆棒、壶差倍、等量代换。",
    ]
    for t in tips:
        put(c, LM, y, t, 11)
        y -= 7 * mm
    y -= 4 * mm
    put(c, LM, y, "本周题型一览", 13, bold=True)
    y -= 8 * mm
    overview = [
        "Day1  口算·比大小·竖式落位  + 人数（我和 n 同学）",
        "Day2  竖式验算  + 往返路程  + 重叠入门",
        "Day3  商中间有 0  + 重叠/拼插巩固",
        "Day4  壶+水杯差倍  + 等量代换（写中间桥）",
        "Day5  本周小测（口算/比大小/竖式 + 五类应用）",
    ]
    for t in overview:
        put(c, LM + 2 * mm, y, t, 11)
        y -= 7 * mm
    y -= 8 * mm
    put(c, LM, y, "姓名：____________　　日期：____月____日　　用时：______ 分钟", 11)
    footer(c, 1, f"{FOOT} 封面")
    c.showPage()


def draw_day1(c):
    y = day_header(c, "Day 1｜除法口算·比大小 + 竖式落位 + 人数", "重点：350➗5 类口算；竖式落位验算；「我和 n 同学」=1+n")
    y = tip_box(c, y, "订正提示：竖式每一位都落到商上；验算不等就改。人数先圈「我和几名」。")

    y = section(c, y, "A. 口算　约 3 分钟")
    y = oral_row(c, y, [(1, f"350 {DIV} 5"), (2, f"420 {DIV} 6"), (3, f"280 {DIV} 4")])
    y = oral_row(c, y, [(4, f"630 {DIV} 7"), (5, "150 × 6"), (6, f"480 {DIV} 6")])
    y = oral_row(c, y, [(7, f"560 {DIV} 8"), (8, "90 × 4"), (9, f"240 {DIV} 3")])
    put(c, LM, y, "(5) 末 0：先算 15×6，再添 0。", 9.5)
    y -= 6.5 * mm

    y = section(c, y, "B. 竖式除法　大空格；商写满每一位；每题验算")
    box_w, box_h = 58 * mm, 34 * mm
    gap = 4 * mm
    top = y + 1 * mm
    xs = [LM, LM + box_w + gap, LM + 2 * (box_w + gap)]
    for i, (lab, a, b) in enumerate([("(10)", "738", "6"), ("(11)", "816", "6"), ("(12)", "654", "6")]):
        dgrid(c, xs[i], top, lab, a, b, box_w, box_h)
    y = top - (6 * mm + box_h) - 3 * mm

    y = section(c, y, "C. 比大小（填 >、< 或 =）")
    put(c, LM, y, f"(13) 240 {DIV} 3  ○  90", 12)
    put(c, LM + 68 * mm, y, f"(14) 140 {DIV} 7  ○  140 {DIV} 2", 12)
    y -= 7 * mm
    put(c, LM, y, f"(15) 400 {DIV} 5  ○  300 {DIV} 3", 12)
    y -= 5.5 * mm
    put(c, LM, y, "同被除数：除数越大商越小。两边都变时先算（或估）再填。", 9.5)
    y -= 7 * mm

    y = section(c, y, "D. 解决问题")
    put(c, LM, y, "(16) 亮亮和 5 名同学一共折了 312 只纸鹤。平均每人折 50 只吗？", 11.5)
    y -= 8 * mm
    put(c, LM + 3 * mm, y, "先：一共 ______ 人。再判断并简要说明：", 11)
    y -= 11 * mm
    y = answer_block(c, y, n=5, step=16 * mm)

    footer(c, 2, f"{FOOT} Day1　人数=1+n；竖式验算")
    c.showPage()


def draw_day2(c):
    y = day_header(c, "Day 2｜竖式验算 + 往返路程 + 重叠入门", "重点：验算改错；往返=多走×2+全程；重叠先画简图")
    y = tip_box(c, y, "往返：出去又回来是 ×2，还要加上完整一趟。重叠：捆成求每根 → (总长+重叠×处数)÷根数。")

    y = section(c, y, "A. 口算　做完挑 3 题用乘法验算")
    y = oral_row(c, y, [(1, f"360 {DIV} 4"), (2, f"450 {DIV} 5"), (3, f"270 {DIV} 3")])
    y = oral_row(c, y, [(4, f"640 {DIV} 8"), (5, "120 × 7"), (6, f"540 {DIV} 9")])
    y = oral_row(c, y, [(7, f"210 {DIV} 7"), (8, "80 × 6"), (9, f"490 {DIV} 7")])
    y -= 1 * mm

    y = section(c, y, "B. 竖式除法　每题旁写验算")
    box_w, box_h = 58 * mm, 34 * mm
    gap = 4 * mm
    top = y + 1 * mm
    xs = [LM, LM + box_w + gap, LM + 2 * (box_w + gap)]
    for i, (lab, a, b) in enumerate([("(10)", "945", "7"), ("(11)", "852", "6"), ("(12)", "728", "7")]):
        dgrid(c, xs[i], top, lab, a, b, box_w, box_h)
    y = top - (6 * mm + box_h) - 3 * mm

    y = section(c, y, "C. 解决问题")
    put(c, LM, y, "(13) 家离学校 460 米。走出 120 米忘带课本，回家拿了再去学校。一共走了多少米？", 11)
    y -= 7 * mm
    put(c, LM + 3 * mm, y, "提示：出去又回来是 ×2，还要加上完整一趟到学校。", 9.5)
    y -= 10 * mm
    y = answer_block(c, y, n=4, step=13.5 * mm)
    y -= 5 * mm
    put(c, LM, y, "(14) 3 根同样长木棒捆成总长 25 分米，重叠 2 处各 1 分米。每根长多少分米？", 11)
    y -= 7 * mm
    put(c, LM + 3 * mm, y, "先画简图：几根、几处重叠。", 9.5)
    y -= 10 * mm
    y = answer_block(c, y, n=4, step=13.5 * mm)

    footer(c, 3, f"{FOOT} Day2　往返×2+全程；重叠画图")
    c.showPage()


def draw_day3(c):
    y = day_header(c, "Day 3｜商中间有 0 + 重叠/拼插巩固", "重点：商中间可能有 0；勿漏位；拼插求总长要减重叠")
    y = tip_box(c, y, "捆成求每根：(总长+重叠×处数)÷根数。拼插求总长：每块×块数 − 重叠×(块数−1)。")

    y = section(c, y, "A. 口算")
    y = oral_row(c, y, [(1, f"320 {DIV} 4"), (2, f"560 {DIV} 7"), (3, f"180 {DIV} 6")])
    y = oral_row(c, y, [(4, f"720 {DIV} 8"), (5, "250 × 4"), (6, f"630 {DIV} 9")])
    y = oral_row(c, y, [(7, f"350 {DIV} 7"), (8, "60 × 8"), (9, f"420 {DIV} 5")])
    y -= 1 * mm

    y = section(c, y, "B. 竖式除法　注意商中间可能有 0；勿漏位")
    box_w, box_h = 58 * mm, 34 * mm
    gap = 4 * mm
    top = y + 1 * mm
    xs = [LM, LM + box_w + gap, LM + 2 * (box_w + gap)]
    for i, (lab, a, b) in enumerate([("(10)", "636", "6"), ("(11)", "725", "5"), ("(12)", "848", "4")]):
        dgrid(c, xs[i], top, lab, a, b, box_w, box_h)
    y = top - (6 * mm + box_h) - 3 * mm

    y = section(c, y, "C. 解决问题（重叠：先画简图数清重叠处）")
    put(c, LM, y, "(13) 4 根同样长木棒接成总长 30 分米，重叠 3 处各 2 分米。每根长多少分米？", 11)
    y -= 10 * mm
    y = answer_block(c, y, n=4, step=13.5 * mm)
    y -= 5 * mm
    put(c, LM, y, "(14) 5 块积木每块 9 厘米，连接处每处重叠 1 厘米。接成一条总长多少厘米？", 11)
    y -= 7 * mm
    put(c, LM + 3 * mm, y, "拼插求总长：每块×块数 − 重叠×(块数−1)。", 9.5)
    y -= 10 * mm
    y = answer_block(c, y, n=4, step=13.5 * mm)

    footer(c, 4, f"{FOOT} Day3　商中间有0；重叠/拼插")
    c.showPage()


def draw_day4(c):
    y = day_header(c, "Day 4｜壶+水杯差倍 + 等量代换（写中间桥）", "重点：差倍求每杯与空壶；代换一步一行写中间量")
    y = tip_box(
        c,
        y,
        "壶差倍：两次重量差=多倒杯数×每杯；壶重=连壶−杯数×每杯。",
        "等量代换：先求中间桥（如 1 蓝=? 红），再代入。",
    )

    y = section(c, y, "A. 口算")
    y = oral_row(c, y, [(1, f"280 {DIV} 7"), (2, f"360 {DIV} 6"), (3, f"450 {DIV} 9")])
    y = oral_row(c, y, [(4, "160 × 5"), (5, f"540 {DIV} 6"), (6, f"480 {DIV} 8")])
    y = oral_row(c, y, [(7, f"210 {DIV} 3"), (8, "70 × 9"), (9, f"350 {DIV} 5")])
    y -= 1 * mm

    y = section(c, y, "B. 竖式除法")
    box_w, box_h = 58 * mm, 32 * mm
    gap = 4 * mm
    top = y + 1 * mm
    xs = [LM, LM + box_w + gap, LM + 2 * (box_w + gap)]
    for i, (lab, a, b) in enumerate([("(10)", "972", "6"), ("(11)", "805", "5"), ("(12)", "693", "3")]):
        dgrid(c, xs[i], top, lab, a, b, box_w, box_h)
    y = top - (6 * mm + box_h) - 2.5 * mm

    y = section(c, y, "C. 解决问题")
    put(c, LM, y, "(15) 空壶倒入 2 杯水连壶 480 克；倒入 4 杯连壶 860 克。每杯？空壶？", 11)
    y -= 7 * mm
    put(c, LM + 3 * mm, y, "差倍：两次差 = 多倒杯数 × 每杯；壶重 = 连壶 − 杯数×每杯。", 9.5)
    y -= 10 * mm
    y = answer_block(c, y, n=4, step=12.5 * mm)
    y -= 4 * mm
    put(c, LM, y, "(16) 2 黄竹条总长 = 4 蓝；3 蓝 = 6 红。1 黄等于几根红？（写出中间桥）", 11)
    y -= 7 * mm
    put(c, LM + 3 * mm, y, "先求 1 蓝 = ? 红，再代入。一步一行写。", 9.5)
    y -= 10 * mm
    y = answer_block(c, y, n=5, step=11.5 * mm)

    footer(c, 5, f"{FOOT} Day4　壶差倍；等量代换写桥")
    c.showPage()


def oral_row_tight(c, y: float, items: list[tuple[int, str]], col_w: float = 60 * mm) -> float:
    for i, (n, expr) in enumerate(items):
        x = LM + i * col_w
        put(c, x, y, f"({n})", 10)
        put(c, x + 8 * mm, y, f"{expr} = ______", 12)
    return y - 6.2 * mm


def draw_day5(c):
    y = day_header(c, "Day 5｜本周小测（约 15～18 分钟）", "总分 35 分 · 目标建议 ≥ 28 分 · 做完先自查再对答案")
    put(c, LM, y, "一、口算（每题 1 分，共 8 分）", 12, bold=True)
    y -= 6 * mm
    y = oral_row_tight(c, y, [(1, f"350 {DIV} 5"), (2, f"420 {DIV} 6"), (3, f"280 {DIV} 4")])
    y = oral_row_tight(c, y, [(4, "150 × 6"), (5, f"540 {DIV} 9"), (6, f"640 {DIV} 8")])
    y = oral_row_tight(c, y, [(7, f"240 {DIV} 3"), (8, "80 × 7")])

    put(c, LM, y, "二、比大小（每题 1 分，共 3 分）", 12, bold=True)
    y -= 6 * mm
    put(c, LM, y, f"(9) 240 {DIV} 3 ○ 90", 11.5)
    put(c, LM + 55 * mm, y, f"(10) 140 {DIV} 7 ○ 140 {DIV} 2", 11.5)
    put(c, LM + 125 * mm, y, f"(11) 360 {DIV} 4 ○ 80", 11.5)
    y -= 6.5 * mm

    put(c, LM, y, "三、竖式除法（每题 2 分，共 8 分；写验算）", 12, bold=True)
    y -= 1.2 * mm
    # 仍保持偏大空格；略收高度给应用题手写行
    box_w, box_h = 44 * mm, 22 * mm
    gap = 3 * mm
    top = y
    xs = [LM + i * (box_w + gap) for i in range(4)]
    for i, (lab, a, b) in enumerate(
        [("(12)", "738", "6"), ("(13)", "816", "6"), ("(14)", "945", "7"), ("(15)", "636", "6")]
    ):
        dgrid(c, xs[i], top, lab, a, b, box_w, box_h)
    y = top - (6 * mm + box_h) - 1.2 * mm

    put(c, LM, y, "四、解决问题（共 16 分）", 12, bold=True)
    y -= 4.5 * mm
    apps = [
        ("(16)（3 分）妙妙和 5 名同学共打 306 个气球。平均每人约 50 个吗？先：一共 ____ 人。", 3),
        ("(17)（3 分）家离公司 580 米；走出 170 米忘带证件又回家再去公司，共走多少米？", 3),
        ("(18)（3 分）3 根同样长木棒捆成总长 22 分米，重叠 2 处各 1 分米。每根多长？", 3),
        ("(19)（4 分）空壶+2 杯=550 克；空壶+4 杯=950 克。每杯水？空壶？", 3),
        ("(20)（3 分）2 黄=5 蓝；3 蓝=6 红。1 黄等于几根红？（写出中间桥）", 3),
    ]
    for line, n_lines in apps:
        put(c, LM, y, line, 10)
        y -= 5 * mm
        y = answer_block(c, y, n=n_lines, step=8.4 * mm)
        y -= 1.0 * mm

    put(c, LM, y, "得分：______ / 35", 11, bold=True)
    footer(c, 6, f"{FOOT} Day5 小测　五类应用全覆盖")
    c.showPage()


def draw_answers(c):
    put(c, LM, H - 14 * mm, "家长专用 · 答案页（请勿先发给孩子）", 15, bold=True)
    put(c, LM, H - 20.5 * mm, "冲 90 · 第 2 周专项练习", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 23 * mm, RM, H - 23 * mm)
    c.setStrokeGray(0)
    y = H - 30 * mm

    blocks = [
        ("Day 1", [
            "A. 70；70；70；90；900；80；70；360；80",
            f"B. (10)123（验算123×6=738；勿写成121⋯2）(11)136（勿停在13⋯3）(12)109",
            f"C. (13)<（80<90）(14)<（同被除数：20<70）(15)<（80<100）",
            "D. (16)一共6人；50×6=300，312>300（或312÷6=52），平均略多于50/大约有。",
        ]),
        ("Day 2", [
            "A. 90；90；90；80；840；60；30；480；70",
            "B. (10)135；(11)142；(12)104",
            "C. (13)120×2+460=700（米）　(14)(25+1×2)÷3=9（分米）",
        ]),
        ("Day 3", [
            "A. 80；80；30；90；1000；70；50；480；84",
            "B. (10)106；(11)145；(12)212",
            "C. (13)(30+2×3)÷4=9（分米）　(14)9×5−1×4=41（厘米）",
        ]),
        ("Day 4", [
            "A. 40；60；50；800；90；60；70；630；70",
            "B. (10)162；(11)161；(12)231",
            "C. (15)860−480=380→每杯190克；空壶480−190×2=100克",
            "　　(16)1蓝=2红 → 4蓝=8红 → 2黄=8红 → 1黄=4红",
        ]),
        ("Day 5 小测", [
            "一、70；70；70；900；60；80；80；560",
            "二、<；<；>（90>80）",
            "三、123；136；135；106",
            "四、(16)一共6人；50×6=300，306≈300（或306÷6=51），约有/略多",
            "　　(17)170×2+580=920（米）　(18)(22+1×2)÷3=8（分米）",
            "　　(19)差400→每杯200克；空壶550−200×2=150克",
            "　　(20)1蓝=2红 → 5蓝=10红 → 2黄=10红 → 1黄=5红",
        ]),
    ]
    for title, lines in blocks:
        put(c, LM, y, title, 11.5, bold=True)
        y -= 5.5 * mm
        for line in lines:
            y = wrap_put(c, y, line, 9.8, indent=2 * mm)
        y -= 1.5 * mm

    y -= 1 * mm
    put(c, LM, y, "题型分布：人数 Day1/5；往返 Day2/5；重叠 Day2/3/5；壶差倍 Day4/5；等量代换 Day4/5。", 9.5)
    y -= 5 * mm
    put(c, LM, y, "竖式/口算/比大小每日均有；Day5 为综合小测。", 9.5)
    footer(c, 7, f"{FOOT} 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "冲90-第2周-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("冲90第2周专项练习-打印版")
    c.setAuthor("Jeremy-Study")
    draw_cover(c)
    draw_day1(c)
    draw_day2(c)
    draw_day3(c)
    draw_day4(c)
    draw_day5(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
