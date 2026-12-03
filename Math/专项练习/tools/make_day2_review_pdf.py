#!/usr/bin/env python3
"""生成「冲90-第1周-Day2巩固」A4 打印 PDF（练习页 + 家长答案页）。

特点：
- 竖式用大方格（每格 13mm x 12mm），含「进位/退位」小行，比 make_print_pdf.py 更疏
- 除号统一为 Unicode U+2797（➗）。系统字体多为彩色位图，故用 assets/divide_u2797.png 嵌入
- 运算符用 DejaVu Sans（含 × 和 −），中文用 STSong-Light

依赖：reportlab
输出：Math/专项练习/冲90-第1周-Day2巩固-打印版.pdf
"""

from __future__ import annotations

from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as canvas_mod

CN = "STSong-Light"
pdfmetrics.registerFont(UnicodeCIDFont(CN))
pdfmetrics.registerFont(TTFont("DJ", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))

ROOT = Path(__file__).resolve().parents[1]
DIV_IMG = Path(__file__).resolve().parent / "assets" / "divide_u2797.png"
DIV = "\u2797"
W, H = A4
LM = 16 * mm
FOOT = "冲90 第1周 Day2 巩固"


def is_cn(ch: str) -> bool:
    o = ord(ch)
    return o >= 0x2E80 and ch != DIV


def text_width(s: str, size: float) -> float:
    w = 0.0
    for ch in s:
        if ch == DIV:
            w += size * 0.95
        elif is_cn(ch):
            w += pdfmetrics.stringWidth(ch, CN, size)
        else:
            w += pdfmetrics.stringWidth(ch, "DJ", size)
    return w


def put(c, x: float, y: float, s: str, size: float = 14, bold: bool = False) -> float:
    """混排文字：中文 STSong，数字/符号 DejaVu，➗ 用图片。返回结束 x。"""
    for ch in s:
        if ch == DIV:
            d = size * 0.85
            c.drawImage(str(DIV_IMG), x + size * 0.05, y - size * 0.12, d, d, mask="auto")
            x += size * 0.95
        elif is_cn(ch):
            c.setFont(CN, size)
            c.drawString(x, y, ch)
            x += pdfmetrics.stringWidth(ch, CN, size)
        else:
            f = "DJB" if bold else "DJ"
            c.setFont(f, size)
            c.drawString(x, y, ch)
            x += pdfmetrics.stringWidth(ch, f, size)
    return x


def footer(c, page: int, title: str = FOOT):
    c.setFillGray(0.4)
    put(c, LM, 9 * mm, title, 8)
    r = f"第 {page} 页"
    put(c, W - LM - text_width(r, 8), 9 * mm, r, 8)
    c.setFillGray(0)


def header(c, title: str, sub: str):
    put(c, LM, H - 18 * mm, title, 18, bold=True)
    put(c, LM, H - 25 * mm, sub, 10)
    put(c, LM, H - 32 * mm, "姓名：__________    日期：____月____日    用时：______ 分钟    对____题  错____题", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 35 * mm, W - LM, H - 35 * mm)
    c.setStrokeGray(0)


def section(c, y: float, s: str) -> float:
    put(c, LM, y, s, 13, bold=True)
    return y - 8 * mm


CW, CH = 13 * mm, 12 * mm


def vgrid(c, x: float, y_top: float, label: str, a: str, op: str, b: str, ncols: int = 5, est: str | None = None):
    """大空格竖式。x,y_top 为左上角；返回占用高度。"""
    put(c, x, y_top - 4 * mm, label, 12, bold=True)
    gx = x + 5 * mm
    carry_h = 8 * mm
    top = y_top - 7 * mm
    c.setLineWidth(0.4)
    c.setStrokeGray(0.55)
    c.setDash(1.5, 1.5)
    for i in range(ncols):
        c.rect(gx + CW + i * CW, top - carry_h, CW, carry_h)
    c.setDash()
    c.setStrokeGray(0.45)
    for r in range(3):
        for i in range(ncols):
            c.rect(gx + CW + i * CW, top - carry_h - (r + 1) * CH, CW, CH)
    c.setStrokeGray(0)
    put(c, gx + CW * 0.3, top - carry_h - CH * 0.72, op, 18, bold=True)
    for row, digits in enumerate((a, b)):
        yy = top - carry_h - row * CH - CH * 0.72
        for k, ch in enumerate(reversed(digits)):
            col = ncols - 1 - k
            put(c, gx + CW + col * CW + CW * 0.3, yy, ch, 20)
    c.setLineWidth(1.4)
    ly = top - carry_h - 2 * CH
    c.line(gx, ly, gx + CW * (ncols + 1), ly)
    c.setLineWidth(1)
    used = 7 * mm + carry_h + 3 * CH
    if est:
        put(c, x, y_top - used - 5 * mm, est, 11)
        used += 8 * mm
    return used


def draw_practice(c):
    # ---------- 第 1 页：口算 + 大空格竖式 ----------
    header(c, "冲 90 · 第 1 周 · Day2 巩固", "苏教版三年级上 · 针对：进位乘、退位减、隔0退位、看错加减号、混合运算加法进位")
    y = H - 44 * mm
    y = section(c, y, "一、口算（5 分钟）　做完在题号旁画 √，不会的先空着再回头")
    rows = [
        ["180 × 2 =", "150 × 4 =", "240 × 3 ="],
        ["93 − 58 =", "82 − 47 =", "61 − 28 ="],
        ["160 × 3 =", "125 × 4 =", f"72 {DIV} 8 ="],
        ["100 − 46 =", "210 × 4 =", f"56 {DIV} 7 ="],
    ]
    n = 1
    colx = [LM, LM + 62 * mm, LM + 124 * mm]
    for r in rows:
        for i, t in enumerate(r):
            put(c, colx[i], y, f"({n})", 10)
            put(c, colx[i] + 9 * mm, y, t + " ______", 14)
            n += 1
        y -= 10.5 * mm
    y -= 3 * mm
    y = section(c, y, "二、竖式（先估算再算）　进位写在上面小格里，退位在上一位点点或划掉")
    top = y + 2 * mm
    h1 = vgrid(c, LM, top, "(1)", "702", "−", "435", est=None)
    vgrid(c, LM + 92 * mm, top, "(2)", "803", "−", "456", est=None)
    top2 = top - h1 - 8 * mm
    vgrid(c, LM, top2, "(3)", "176", "×", "5", est="估算：约 ___ × 5 = ______")
    vgrid(c, LM + 92 * mm, top2, "(4)", "305", "×", "6", est="估算：约 ___ × 6 = ______")
    footer(c, 1)
    c.showPage()

    # ---------- 第 2 页：圈符号 / 0 的个数 / 估算 / 括号 ----------
    header(c, "冲 90 · 第 1 周 · Day2 巩固", "（续）先圈符号、再统一单位；积的 0；括号里的加法别进错位")
    y = H - 44 * mm
    y = section(c, y, "三、圈出加减号，再计算（单位不同先统一）")
    put(c, LM, y + 1 * mm, "提示：看到「−」不能加；看到「+」不能减。先圈，再算。", 10)
    y -= 8 * mm
    items = [
        "(1)  910 ○ 456 = ______          （把题里的符号圈出来：910 − 456）",
        "(2)  6 千米 − 2500 米 = ______ 米      圈出：－    先统一：6 千米 = ______ 米",
        "(3)  3 千克 − 1200 克 = ______ 克      先统一：3 千克 = ______ 克",
        "(4)  5 米 − 280 厘米 = ______ 厘米      先统一：5 米 = ______ 厘米",
    ]
    items[0] = "(1)  910 − 456 = ______        （先把「−」圈出来，再列竖式或心算）"
    for t in items:
        put(c, LM, y, t, 13)
        y -= 12 * mm
    y -= 1 * mm
    y = section(c, y, "四、积的 0 个数与估算")
    d_items = [
        "(1)  5 × 4 = ______，5 × 400 = ______，积的末尾一共有 ______ 个 0。",
        "(2)  25 × 4 = ______，25 × 40 = ______，积的末尾一共有 ______ 个 0。",
        "(3)  496 × 8 的积一定（    ）4000。（填 ＞ 或 ＜，提示：496 接近 500）",
        "(4)  小明说 180 × 2 = 260。估算：180 约是 ___，___ × 2 = ______，小明（ 对 / 错 ），正确得数 ______。",
    ]
    for t in d_items:
        put(c, LM, y, t, 12.5)
        y -= 11 * mm
    y -= 2 * mm
    y = section(c, y, "五、计算（括号里的加法进位要小心，旁边可打草稿）")
    put(c, LM, y, "(1)  (268 + 155) × 4", 13)
    put(c, LM + 92 * mm, y, "(2)  (359 + 163) × 5", 13)
    y -= 6 * mm
    for ox in (0, 92):
        put(c, LM + ox * mm, y - 6 * mm, "= ____ × ____", 13)
        put(c, LM + ox * mm, y - 18 * mm, "= ____________", 13)
    c.setDash(1.5, 1.5)
    c.setStrokeGray(0.6)
    for ox in (0, 92):
        c.rect(LM + ox * mm + 42 * mm, y - 23 * mm, 34 * mm, 22 * mm)
    put(c, LM + 42 * mm + 2, y - 26 * mm, "草稿格", 8)
    put(c, LM + 134 * mm + 2, y - 26 * mm, "草稿格", 8)
    c.setDash()
    c.setStrokeGray(0)
    y -= 34 * mm
    put(c, LM, y, f"(3)  280 − 28 {DIV} 7", 13)
    put(c, LM + 92 * mm, y, f"(4)  400 − (76 + 148)", 13)
    put(c, LM, y - 8 * mm, "先算：______", 13)
    put(c, LM + 92 * mm, y - 8 * mm, "先算：______", 13)
    put(c, LM, y - 16 * mm, "= ______________", 13)
    put(c, LM + 92 * mm, y - 16 * mm, "= ______________", 13)
    footer(c, 2)
    c.showPage()

    # ---------- 第 3 页：24 时 + 综合算式 ----------
    header(c, "冲 90 · 第 1 周 · Day2 巩固", "（续）24 时计时与综合算式")
    y = H - 44 * mm
    y = section(c, y, "六、营业时间（用 24 时计时算）")
    put(c, LM, y, "(1)  超市早上 9:00 开门，晚上 9:30 关门。", 13)
    y -= 8 * mm
    put(c, LM, y, "      晚上 9 时 30 分 = ______ 时 ______ 分（24 时计时）", 13)
    y -= 8 * mm
    put(c, LM, y, "      全天营业时间：______ 时 ______ 分 − ______ 时 = ______ 小时 ______ 分", 13)
    y -= 11 * mm
    put(c, LM, y, "(2)  面包店早上 7:30 开门，晚上 8:00 关门。营业了几小时几分？", 13)
    y -= 8 * mm
    put(c, LM, y, "      列式：______ 时 ______ 分 − ______ 时 ______ 分 = ______ 小时 ______ 分", 13)
    y -= 6 * mm
    put(c, LM, y, "小提醒：先把「晚上几时」改成 24 时计时，再减开门时间。", 10)
    y -= 14 * mm
    y = section(c, y, "七、解决问题（列综合算式）")
    put(c, LM, y, "书店上午卖出故事书 276 本，下午卖出 158 本，每本 5 元。", 13)
    y -= 8 * mm
    put(c, LM, y, "这天故事书一共卖了多少元？", 13)
    y -= 8 * mm
    put(c, LM, y, "要求：写成一个综合算式（要用括号）。", 10)
    y -= 6 * mm
    c.setDash(1.5, 1.5)
    c.setStrokeGray(0.6)
    c.rect(LM, y - 38 * mm, 78 * mm, 38 * mm)
    put(c, LM + 2, y - 42 * mm, "草稿：括号里的加法竖式可写这里", 8)
    c.setDash()
    c.setStrokeGray(0)
    put(c, LM + 84 * mm, y - 14 * mm, "综合算式：", 13)
    c.line(LM + 84 * mm, y - 22 * mm, W - LM, y - 22 * mm)
    c.line(LM + 84 * mm, y - 32 * mm, W - LM, y - 32 * mm)
    put(c, LM + 84 * mm, y - 30 * mm, "答：", 13)
    y -= 56 * mm
    put(c, LM, y, "交卷前自查：□ 每道题都做了  □ 圈出了 + / −  □ 乘法有估算  □ 24时计时已改", 11)
    y -= 12 * mm
    put(c, LM, y, "错因栏：进位漏加 / 退位错 / 看错符号 / 单位没统一 / 没做完", 10)
    footer(c, 3)
    c.showPage()


def draw_answers(c):
    put(c, LM, H - 20 * mm, "家长专用 · 答案页（请勿先发给孩子）", 16, bold=True)
    put(c, LM, H - 28 * mm, "冲 90 · 第 1 周 · Day2 巩固", 11)
    c.setStrokeGray(0.6)
    c.line(LM, H - 31 * mm, W - LM, H - 31 * mm)
    c.setStrokeGray(0)
    y = H - 40 * mm
    lines = [
        ("一、口算", ""),
        ("", "(1) 360   (2) 600   (3) 720   (4) 35   (5) 35   (6) 33"),
        ("", f"(7) 480   (8) 500   (9) 9   (10) 54   (11) 840   (12) 8"),
        ("", f"注：180 × 2：个位 0；十位 8 × 2 = 16 写 6 进 1；百位 1 × 2 + 1 = 3，得 360。72 {DIV} 8 = 9；56 {DIV} 7 = 8"),
        ("二、竖式", ""),
        ("", "(1) 702 − 435 = 267    个位 2 不够减，十位是 0，先向百位借：百位 7 变 6，十位 0 变 10，再借给个位后十位剩 9。个位 12 − 5 = 7，十位 9 − 3 = 6，百位 6 − 4 = 2"),
        ("", "(2) 803 − 456 = 347    同上：隔 0 退位，十位剩 9，9 − 5 = 4；个位 13 − 6 = 7；百位 7 − 4 = 3"),
        ("", "(3) 176 × 5 = 880    估算 200 × 5 = 1000，880 在附近（6×5=30 写0进3；7×5=35+3=38 写8进3；1×5=5+3=8）"),
        ("", "(4) 305 × 6 = 1830    估算 300 × 6 = 1800（5×6=30 写0进3；0×6+3=3；3×6=18）"),
        ("三、圈符号", ""),
        ("", "(1) 454   (2) 3500 米（6 千米=6000 米，6000−2500）   (3) 1800 克（3000−1200）   (4) 220 厘米（500−280）"),
        ("四、0 的个数与估算", ""),
        ("", "(1) 20；2000；3 个   (2) 100；1000；3 个   (3) ＜（500×8=4000，496 比 500 小）"),
        ("", "(4) 约 200 × 2 = 400；小明错；360（百位 1 × 2 = 2 再加十位进位 1 = 3）"),
        ("五、计算", ""),
        ("", "(1) (268+155)×4 = 423×4 = 1692（8+5=13 进1，6+5+1=12 进1，2+1+1=4）"),
        ("", "(2) (359+163)×5 = 522×5 = 2610（9+3=12 进1，5+6+1=12 进1，3+1+1=5）"),
        ("", f"(3) 280 − 28 {DIV} 7 = 280 − 4 = 276   (4) 400 − (76+148) = 400 − 224 = 176（6+8=14 进1，7+4+1=12 进1，1+1=2）"),
        ("六、营业时间", ""),
        ("", "(1) 21 时 30 分；21 时 30 分 − 9 时 = 12 小时 30 分"),
        ("", "(2) 20 时 − 7 时 30 分 = 12 小时 30 分（8:00 晚上 = 20 时）"),
        ("七、应用题", ""),
        ("", "(276+158)×5 = 434×5 = 2170（元）  答：这天一共卖了 2170 元。"),
        ("", "（6+8=14 进1，7+5+1=13 进1，2+1+1=4 → 434）"),
    ]
    for head, body in lines:
        if head:
            y -= 3 * mm
            put(c, LM, y, head, 12, bold=True)
            y -= 7 * mm
        else:
            # 手动折行（按宽度）
            words = body
            cur = ""
            for ch in words:
                if text_width(cur + ch, 10.5) > (W - 2 * LM - 4 * mm):
                    put(c, LM + 3 * mm, y, cur, 10.5)
                    y -= 6 * mm
                    cur = ch
                else:
                    cur += ch
            if cur:
                put(c, LM + 3 * mm, y, cur, 10.5)
                y -= 6 * mm
    y -= 6 * mm
    put(c, LM, y, "错点对照：进位乘(180×2) → 一、二(3)(4)、四(4)、五；退位/隔0 → 一、二(1)(2)；", 10)
    y -= 6 * mm
    put(c, LM + 3 * mm, y, "看成加法 → 三；积的0 → 四；括号加法进位 → 五、七；24时计时 → 六。", 10)
    footer(c, 4, "冲90 第1周 Day2 巩固 答案页")
    c.showPage()


def main() -> None:
    out = ROOT / "冲90-第1周-Day2巩固-打印版.pdf"
    c = canvas_mod.Canvas(str(out), pagesize=A4)
    c.setTitle("冲90第1周Day2巩固-打印版")
    c.setAuthor("Jeremy-Study")
    draw_practice(c)
    draw_answers(c)
    c.save()
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
