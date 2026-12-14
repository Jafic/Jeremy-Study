#!/usr/bin/env python3
"""生成「冲90-第2周-错题加练」A4 打印 PDF（练习 1 页 + 家长答案 1 页）。

重点：2026-12-14 错题——除法口算/比大小/竖式落位；重叠；人数；往返；壶差倍；等量代换。
复用 make_day2_review_pdf.py 的字体、➗ 图片嵌入（assets/divide_u2797.png）。
卷面除号一律为 U+2797（➗），不使用 ÷ 或 /。
竖式除法用偏大空白框，便于三年级手写。

依赖：reportlab
输出：Math/专项练习/冲90-第2周-错题加练-打印版.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_day2_review_pdf as base  # noqa: E402
from make_day2_review_pdf import DIV, LM, ROOT, W, H, footer, put, section, text_width  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfgen import canvas as canvas_mod  # noqa: E402

TITLE = "冲90 第2周 错题当天加练"
RM = W - LM


def tip_box(c, y: float) -> float:
    box_h = 13 * mm
    c.setFillGray(0.93)
    c.rect(LM, y - box_h + 3 * mm, W - 2 * LM, box_h, fill=1, stroke=0)
    c.setFillGray(0)
    put(c, LM + 2 * mm, y, "订正提示：竖式除法每一位都要落到商上；算完验算 商×除数(+余数)=被除数。", 11, bold=True)
    y -= 5.5 * mm
    put(c, LM + 2 * mm, y, "重叠先画简图；「我和 n 同学」= 1+n 人；往返 = 多走×2 + 全程。", 11, bold=True)
    return y - 7 * mm


def dgrid(c, x: float, y_top: float, label: str, dividend: str, divisor: str, box_w: float, box_h: float) -> float:
    """大空格除法竖式框。返回占用高度。"""
    put(c, x, y_top - 3.5 * mm, label, 11, bold=True)
    put(c, x + 11 * mm, y_top - 3.5 * mm, f"{dividend} {DIV} {divisor}", 12.5)
    put(c, x + 42 * mm, y_top - 3.5 * mm, "验算：________", 9.5)
    top = y_top - 6 * mm
    c.setStrokeGray(0.45)
    c.setLineWidth(0.8)
    c.rect(x, top - box_h, box_w, box_h)
    # 简易除号支架示意（左除数位 + 横线）
    c.setStrokeGray(0.55)
    c.setLineWidth(0.6)
    inner_x = x + 3 * mm
    bar_y = top - 8 * mm
    put(c, inner_x, bar_y - 1 * mm, divisor, 14)
    c.line(inner_x + 6 * mm, bar_y + 2 * mm, inner_x + 6 * mm, bar_y - 10 * mm)
    c.line(inner_x + 6 * mm, bar_y + 2 * mm, inner_x + box_w - 6 * mm, bar_y + 2 * mm)
    put(c, inner_x + 8 * mm, bar_y - 1 * mm, dividend, 14)
    c.setStrokeGray(0)
    c.setLineWidth(1)
    return 6 * mm + box_h


def draw_practice(c):
    put(c, LM, H - 13 * mm, "冲 90 · 第 2 周 · 错题当天加练", 16, bold=True)
    put(c, LM, H - 19 * mm, "姓名：_________   日期：____月____日   用时：_____ 分钟   对____题 错____题", 10)
    c.setStrokeGray(0.6)
    c.line(LM, H - 21.5 * mm, RM, H - 21.5 * mm)
    c.setStrokeGray(0)
    y = H - 26.5 * mm

    y = tip_box(c, y)

    y = section(c, y, "一、口算与比大小　约 3 分钟")
    colx = [LM, LM + 62 * mm, LM + 124 * mm]
    oral = [
        (f"350 {DIV} 5", 1),
        (f"420 {DIV} 6", 2),
        (f"280 {DIV} 4", 3),
    ]
    for i, (expr, n) in enumerate(oral):
        put(c, colx[i], y, f"({n})", 10)
        put(c, colx[i] + 8 * mm, y, f"{expr} = ______", 13)
    y -= 7.5 * mm
    put(c, LM, y, "(4)", 10)
    put(c, LM + 8 * mm, y, "150 × 6 = ______　　（末 0：先算 15×6，再添 0）", 12.5)
    y -= 8 * mm

    put(c, LM, y, "(5)", 10)
    put(c, LM + 8 * mm, y, f"240 {DIV} 3  ○  90", 12.5)
    put(c, LM + 70 * mm, y, "(6)", 10)
    put(c, LM + 78 * mm, y, f"140 {DIV} 7  ○  140 {DIV} 2", 12.5)
    y -= 7.5 * mm
    put(c, LM, y, "(7)", 10)
    put(c, LM + 8 * mm, y, f"400 {DIV} 5  ○  300 {DIV} 3", 12.5)
    put(c, LM + 80 * mm, y, "(8)", 10)
    put(c, LM + 88 * mm, y, f"360 {DIV} 4  ○  80", 12.5)
    y -= 6 * mm
    put(c, LM, y, "同被除数：除数越大商越小。两边都变时先算（或估）再填 > < =。", 9.5)
    y -= 7 * mm

    y = section(c, y, "二、竖式除法　大空格；商写满每一位；每题验算")
    box_w, box_h = 82 * mm, 32 * mm
    right_x = LM + 92 * mm
    top = y + 1 * mm
    h1 = dgrid(c, LM, top, "(9)", "738", "6", box_w, box_h)
    dgrid(c, right_x, top, "(10)", "816", "6", box_w, box_h)
    top2 = top - h1 - 2.5 * mm
    h2 = dgrid(c, LM, top2, "(11)", "654", "6", box_w, box_h)
    dgrid(c, right_x, top2, "(12)", "945", "7", box_w, box_h)
    y = top2 - h2 - 3.5 * mm

    y = section(c, y, "三、应用薄弱点（先圈关键信息 / 画简图）")
    apps = [
        "(13) 亮亮和 5 名同学一共折了 312 只纸鹤。平均每人折 50 只吗？先：一共 ____ 人。",
        "(14) 家离学校 460 米。走出 120 米忘带课本，回家拿了再去学校。一共走了多少米？",
        "(15) 3 根同样长木棒捆成总长 25 分米，重叠 2 处各 1 分米。每根长多少分米？",
        "(16) 空壶+2 杯水=480 克；空壶+4 杯水=860 克。每杯？空壶？（差倍）",
        "(17) 2 黄竹条=4 蓝；3 蓝=6 红。1 黄等于几根红？（写出中间桥）",
    ]
    for line in apps:
        put(c, LM, y, line, 11)
        y -= 5.8 * mm
        # 答题短线
        c.setStrokeGray(0.55)
        c.setDash(1.2, 1.2)
        c.line(LM + 4 * mm, y + 1.5 * mm, RM - 2 * mm, y + 1.5 * mm)
        c.setDash()
        c.setStrokeGray(0)
        y -= 4.2 * mm

    footer(c, 1, "冲90 第2周 错题加练　竖式验算；重叠画图；人数=1+n；往返×2+全程")
    c.showPage()


def wrap_put(c, y: float, body: str, size: float = 10.5) -> float:
    cur = ""
    for ch in body:
        if text_width(cur + ch, size) > (W - 2 * LM - 4 * mm):
            put(c, LM + 3 * mm, y, cur, size)
            y -= 5.5 * mm
            cur = ch
        else:
            cur += ch
    if cur:
        put(c, LM + 3 * mm, y, cur, size)
        y -= 5.5 * mm
    return y


def draw_answers(c):
    put(c, LM, H - 18 * mm, "家长专用 · 答案页（请勿先发给孩子）", 15, bold=True)
    put(c, LM, H - 25 * mm, "冲 90 · 第 2 周 · 错题当天加练", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 28 * mm, RM, H - 28 * mm)
    c.setStrokeGray(0)
    y = H - 36 * mm
    lines = [
        ("一、口算与比大小", ""),
        ("", f"(1) 70　(2) 70　(3) 70　(4) 900（15×6=90，添 0 → 900）"),
        ("", f"(5) <（240{DIV}3=80 < 90）　(6) <（同被除数：除数 7>2，商 20<70）"),
        ("", f"(7) <（80 < 100）　(8) >（90 > 80）"),
        ("二、竖式除法", ""),
        ("", "(9) 738÷6=123（验算 123×6=738；错解 121⋯2 验算得 728≠738）"),
        ("", "(10) 816÷6=136（勿停在 13⋯3；落下个位 6：36÷6=6）"),
        ("", "(11) 654÷6=109　(12) 945÷7=135"),
        ("三、应用薄弱点", ""),
        ("", "(13) 一共 6 人；50×6=300，312>300（或 312÷6=52），平均略多于 50 / 大约有。"),
        ("", "(14) 120×2+460=700（米）——出去+回来+全程。"),
        ("", "(15) (25+1×2)÷3=9（分米）。勿做成 25×3。"),
        ("", "(16) 860−480=380 为多 2 杯；每杯 190 克；空壶 480−190×2=100 克。"),
        ("", "(17) 1 蓝=2 红 → 4 蓝=8 红 → 2 黄=8 红 → 1 黄=4 红。"),
        ("错点对照", ""),
        ("", "口算÷5/÷6 → 一(1)(2)(3)；末0乘 → 一(4)；比大小 → 一(5)–(8)；"),
        ("", "竖式落位 → 二全部；人数 → 三(13)；往返 → 三(14)；重叠 → 三(15)；壶差倍 → 三(16)；等量代换 → 三(17)。"),
        ("", "题量：共 17 题（口算/比大小 8＋竖式 4＋应用 5）。"),
    ]
    for head, body in lines:
        if head:
            y -= 2 * mm
            put(c, LM, y, head, 11.5, bold=True)
            y -= 6 * mm
        else:
            y = wrap_put(c, y, body, 10)
    footer(c, 2, "冲90 第2周 错题加练 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "冲90-第2周-错题加练-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=base.A4)
    c.setTitle("冲90第2周错题加练-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
