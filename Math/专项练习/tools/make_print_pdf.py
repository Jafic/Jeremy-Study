#!/usr/bin/env python3
"""生成专项练习 A4 打印 PDF（练习页 + 家长答案页）。

依赖：reportlab（Cloud Agent 环境可 pip install --user reportlab）
字体：ReportLab 内置 CID 中文字体 STSong-Light（无需额外字体文件）

约定：
- 运算符请用 ASCII 减号 '-'，乘号可用 'x' 或 '×'，除号可用 '/' 或 '÷'
  （部分 CID 字库缺少 Unicode 数学减号 U+2212）
- 输出：Math/专项练习/<名>-打印版.pdf
"""

from __future__ import annotations

from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import (
    HRFlowable,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)

FONT = "STSong-Light"
pdfmetrics.registerFont(UnicodeCIDFont(FONT))

ROOT = Path(__file__).resolve().parents[1]


def styles():
    s = getSampleStyleSheet()
    s.add(ParagraphStyle(name="CoverTitle", fontName=FONT, fontSize=22, leading=30, alignment=TA_CENTER, spaceAfter=12))
    s.add(ParagraphStyle(name="CoverSub", fontName=FONT, fontSize=12, leading=18, alignment=TA_CENTER, spaceAfter=6))
    s.add(ParagraphStyle(name="DayTitle", fontName=FONT, fontSize=15, leading=22, spaceAfter=8))
    s.add(ParagraphStyle(name="SecTitle", fontName=FONT, fontSize=12, leading=18, spaceBefore=8, spaceAfter=4))
    s.add(ParagraphStyle(name="BodyCN", fontName=FONT, fontSize=11, leading=17, spaceAfter=3))
    s.add(ParagraphStyle(name="Hint", fontName=FONT, fontSize=9.5, leading=14, textColor="#444444", spaceAfter=4))
    s.add(ParagraphStyle(name="AnswerTitle", fontName=FONT, fontSize=14, leading=20, alignment=TA_CENTER, spaceAfter=10))
    s.add(ParagraphStyle(name="MonoBlock", fontName=FONT, fontSize=11, leading=18, spaceBefore=2, spaceAfter=4))
    return s


def hr():
    return HRFlowable(width="100%", thickness=0.6, color="#999999", spaceBefore=4, spaceAfter=8)


def build_week1(out: Path) -> None:
    st = styles()
    story = []

    story.append(Spacer(1, 18 * mm))
    story.append(Paragraph("冲 90 · 第 1 周专项练习", st["CoverTitle"]))
    story.append(Paragraph("A4 打印版 · 练习页与答案页分开", st["CoverSub"]))
    story.append(Paragraph("苏教版三年级上册 · 针对错题：单位换算 / 退位减法 / 括号与审题", st["CoverSub"]))
    story.append(Spacer(1, 8 * mm))
    story.append(hr())
    story.append(Paragraph("打印建议", st["SecTitle"]))
    for line in [
        "1. 打印「练习页」（第 2 页起）。答案页单独打印或先不发给孩子。",
        "2. 建议单面打印，留出订正空间；字号已按三年级书写习惯放大。",
        "3. 每天约 15～20 分钟：口算 → 竖式 → 单位/括号 → 应用题。",
        "4. 错题用红笔订正，并在旁边写错因：进率反了 / 退位忘了 / 没加括号 / 抄错 / 没看清最终问题。",
        "5. 周五小测做完拍照放回 Math/错题集/，便于出第 2 周。",
    ]:
        story.append(Paragraph(line, st["BodyCN"]))
    story.append(Spacer(1, 10 * mm))
    story.append(Paragraph("姓名：____________　　日期：____月____日　　用时：______ 分钟", st["BodyCN"]))
    story.append(PageBreak())

    def pre(text: str):
        return Preformatted(text.rstrip() + "\n", st["MonoBlock"], maxLineLength=100)

    def add_day(title: str, blocks: list):
        story.append(Paragraph(title, st["DayTitle"]))
        story.append(Paragraph("姓名：__________　日期：____/____　对____题　错____题", st["Hint"]))
        story.append(hr())
        for kind, payload in blocks:
            if kind == "sec":
                story.append(Paragraph(payload, st["SecTitle"]))
            elif kind == "pre":
                story.append(pre(payload))
            elif kind == "p":
                story.append(Paragraph(payload, st["BodyCN"]))
            elif kind == "hint":
                story.append(Paragraph(payload, st["Hint"]))
            elif kind == "space":
                story.append(Spacer(1, payload))
        story.append(PageBreak())

    add_day(
        "Day 1｜长度单位进率 + 退位减法",
        [
            ("sec", "A. 口算（3 分钟，全对再停）"),
            (
                "pre",
                """40 x 6 = ______     90 x 7 = ______     150 x 4 = ______
800 / 4 = ______    360 / 6 = ______    450 / 5 = ______
71 - 28 = ______    90 - 37 = ______    100 - 46 = ______""",
            ),
            ("sec", "B. 竖式（写出进位/退位）"),
            (
                "pre",
                """1)  503 - 267                    2)  700 - 438


3)  825 - 639                    4)  671 x 4


5)  408 x 6""",
            ),
            ("space", 6 * mm),
            ("sec", "C. 单位换算（变大单位要 / ，变小单位要 x ）"),
            (
                "pre",
                """1)  8 米 = (________) 厘米                 2)  15 米 = (________) 厘米
3)  600 分米 = (________) 米               4)  90 分米 = (________) 米
5)  7 千米 = (________) 米                 6)  3 千米 200 米 = (________) 米
7)  140 厘米 = (________) 米 (________) 分米
8)  250 厘米 = (________) 米 (________) 分米""",
            ),
            ("sec", "D. 应用题"),
            (
                "p",
                "文具店：笔记本 5 元一本，书包 50 元一个。豆豆买 3 本笔记本和 1 个书包，一共要付多少元？（列综合算式）",
            ),
            ("space", 18 * mm),
            ("p", "列式：_______________________________________________"),
            ("p", "答：_______________________________________________"),
            ("hint", "错因栏（错题填写）：进率反了 / 退位忘了 / 没加括号 / 抄错 / 没看清最终问题"),
        ],
    )

    add_day(
        "Day 2｜统一单位再算 + 括号「先加再乘」",
        [
            ("sec", "A. 口算"),
            (
                "pre",
                """55 x 3 = ______     180 x 2 = ______    103 x 5 = ______
72 / 8 = ______     560 / 7 = ______    240 / 6 = ______
82 - 45 = ______    61 - 27 = ______    93 - 58 = ______""",
            ),
            ("sec", "B. 竖式"),
            (
                "pre",
                """1)  702 - 435                    2)  604 - 278


3)  910 - 456                    4)  259 x 3


5)  176 x 5""",
            ),
            ("space", 4 * mm),
            ("sec", "C. 统一单位再计算（注意括号后的单位）"),
            (
                "pre",
                """1)  5 千米 + 4 千米 = (________) 米
2)  6 千米 - 2500 米 = (________) 米
3)  3 千克 + 5000 克 = (________) 千克
4)  4 吨 - 2000 千克 = (________) 吨
5)  26 毫米 + 34 毫米 = (________) 厘米
6)  4 厘米 - 6 毫米 = (________) 毫米
7)  400 毫米 + 100 毫米  O  50 厘米     （填 >、< 或 =）
8)  800 米 + 1200 米 = (________) 千米""",
            ),
            ("sec", "D. 括号专项（用数 20、4、2）"),
            (
                "pre",
                """1) 先加再乘：______________________ = ______
2) 先减再乘：______________________ = ______
3) 先加再除：______________________ = ______
4) 先乘再加：______________________ = ______""",
            ),
            ("sec", "E. 应用题"),
            ("p", "操场一圈 400 米。小苗跑了 3 圈，再走 200 米，一共走了多少米？列综合算式。"),
            ("space", 12 * mm),
            ("p", "列式：_______________________________________________"),
        ],
    )

    add_day(
        "Day 3｜乘法进位核对 + 综合算式 + 审题",
        [
            ("sec", "A. 口算（做完挑 3 题用乘/除验算）"),
            (
                "pre",
                """44 x 3 = ______     25 x 5 = ______     101 x 4 = ______
420 / 7 = ______    540 / 9 = ______    800 / 8 = ______
71 - 24 = ______    85 - 39 = ______    62 - 28 = ______""",
            ),
            ("sec", "B. 竖式（乘完可在旁验算）"),
            (
                "pre",
                """1)  148 x 2                     2)  278 x 4


3)  506 x 3                     4)  349 + 255


5)  825 - 630""",
            ),
            ("space", 4 * mm),
            ("sec", "C. 按要求写综合算式"),
            (
                "pre",
                """1) 先算 14 - 9，再乘 10。
   ________________________________________________

2) 先算 23 + 31，再除以 6。
   ________________________________________________

3) 72 加上 23 的 2 倍。
   ________________________________________________

4) 已知 ★ + ★ = ▲，72 / ▲ = 9。用一个算式表示，并求 ★。
   算式：____________________________    ★ = ______""",
            ),
            ("sec", "D. 审题训练（先圈关键词，再答题）"),
            (
                "p",
                "爸爸开车去广州，每小时 110 千米。2 小时后，他距离两地<strong>中点</strong>还差 15 千米。爸爸的公司距离广州多少千米？",
            ),
            ("hint", "提示：先求到中点的距离，再想全程是中点的几倍。"),
            ("space", 14 * mm),
            ("p", "列式：_______________________________________________"),
            ("p", "答：_______________________________________________"),
        ],
    )

    add_day(
        "Day 4｜重叠长度 + 单位换算巩固 + 比大小",
        [
            ("sec", "A. 口算"),
            (
                "pre",
                """16 x 6 = ______     30 x 4 = ______     0 x 100 = ______
450 / 5 = ______    360 / 9 = ______    270 / 3 = ______
700 - 430 = ______  382 + 225 = ______  900 + 50 = ______""",
            ),
            ("sec", "B. 竖式"),
            (
                "pre",
                """1)  462 x 7                     2)  590 x 4


3)  104 x 5                     4)  503 - 246


5)  700 - 285""",
            ),
            ("space", 3 * mm),
            ("sec", "C. 单位换算快测（限时约 4 分钟）"),
            (
                "pre",
                """1)  12 米 = (________) 厘米              2)  800 分米 = (________) 米
3)  18 分米 = (________) 厘米            4)  4 厘米 2 毫米 = (________) 毫米
5)  130 厘米 = (________) 米 (________) 分米
6)  7 厘米 5 毫米 = (________) 毫米
7)  2 小时 10 分 = (________) 分
8)  2 千克 = (________) 克""",
            ),
            ("sec", "D. 重叠长度（先画简图：几段、几处重叠）"),
            ("p", "1) 3 根同样长的木棒接成一根长 22 分米的长棒，重叠处有 2 处，每处重叠 1 分米。每根木棒长多少分米？"),
            ("space", 12 * mm),
            ("p", "2) 5 块积木，每块长 8 厘米，连接处每处重叠 1 厘米。接成一条后总长多少厘米？"),
            ("space", 12 * mm),
            ("sec", "E. 比大小（可先估算）"),
            ("p", "下列算式结果<strong>最小</strong>的是（　　）。"),
            ("p", "A. 125 x 7　　　B. 175 x 2　　　C. 271 x 5"),
        ],
    )

    add_day(
        "Day 5｜本周小测（约 15 分钟）",
        [
            ("hint", "总分 40 分。本周目标建议 ≥ 32 分。做完先自查再对答案。"),
            ("sec", "一、口算（每题 1 分，共 8 分）"),
            (
                "pre",
                """180 x 2 = ______    55 x 8 = ______    103 x 5 = ______
800 / 4 = ______    560 / 7 = ______    71 - 24 = ______
82 - 45 = ______    8 + 12 x 8 = ______""",
            ),
            ("sec", "二、竖式（每题 2 分，共 10 分）"),
            (
                "pre",
                """1)  702 - 435                   2)  671 x 4


3)  506 x 3                     4)  825 - 639


5)  278 x 4""",
            ),
            ("space", 3 * mm),
            ("sec", "三、填空（每空 1 分，共 10 分）"),
            (
                "pre",
                """1)  15 米 = (________) 厘米
2)  600 分米 = (________) 米
3)  5 千米 + 4 千米 = (________) 米
4)  3 千克 + 5000 克 = (________) 千克
5)  140 厘米 = (________) 米 (________) 分米
6)  400 毫米 + 100 毫米  O  50 厘米
7)  先加再乘：用 20、4、2 写出算式 ________________
8)  4 厘米 - 6 毫米 = (________) 毫米""",
            ),
            ("sec", "四、解决问题（共 12 分）"),
            ("p", "1)（4 分）豆豆买 2 筒水彩笔，每筒 30 元；又买 1 个书包 50 元。一共多少元？列综合算式。"),
            ("space", 10 * mm),
            ("p", "2)（4 分）明明家离少年宫 2 千米，丽丽家离少年宫 1 千米 200 米，两家在少年宫同一侧。两家相距多少米？"),
            ("space", 10 * mm),
            ("p", "3)（4 分）三根同样长的木棒接成 28 分米，重叠 2 处，每处重叠 2 分米。每根长多少分米？"),
            ("space", 10 * mm),
            ("p", "得分：______ / 40"),
        ],
    )

    story.append(Paragraph("家长专用 · 答案页（请勿先发给孩子）", st["AnswerTitle"]))
    story.append(Paragraph("冲 90 · 第 1 周", st["CoverSub"]))
    story.append(hr())
    answers = [
        (
            "Day 1",
            """A. 240；630；600；200；60；90；43；53；54
B. 236；262；186；2684；2448
C. 800；1500；60；9；7000；3200；1 米 4 分米；2 米 5 分米
D. 5x3+50=65（元）""",
        ),
        (
            "Day 2",
            """A. 165；360；515；9；80；40；37；34；35
B. 267；326；454；777；880
C. 9000；3500；8；2；6；34；=；2
D. (20+4)x2=48；(20-4)x2=32；(20+4)/2=12；20x4+2=82（或合理等价）
E. 400x3+200=1400（米）""",
        ),
        (
            "Day 3",
            """A. 132；125；404；60；60；100；47；46；34
B. 296；1112；1518；604；195
C. 10x(14-9)=50；(23+31)/6=9；72+23x2=118；72/(★+★)=9，★=4
D. 110x2+15=235（到中点），235x2=470（千米）""",
        ),
        (
            "Day 4",
            """A. 96；120；0；90；40；90；270；607；950
B. 3234；2360；520；257；415
C. 1200；80；180；42；1 米 3 分米；75；130；2000
D. (22+1x2)/3=8（分米）；8x5-1x4=36（厘米）
E. B（350 最小；A=875，C=1355）""",
        ),
        (
            "Day 5 小测",
            """一、360；440；515；200；80；47；37；104
二、267；2684；1518；186；1112
三、1500；60；9000；8；1，4；=；(20+4)x2；34
四、30x2+50=110；2000-1200=800；(28+2x2)/3=12""",
        ),
    ]
    for title, body in answers:
        story.append(Paragraph(title, st["SecTitle"]))
        story.append(pre(body))

    def on_page(canvas, doc):
        canvas.saveState()
        canvas.setFont(FONT, 8)
        canvas.drawString(15 * mm, 10 * mm, "冲90·第1周打印版")
        canvas.drawRightString(A4[0] - 15 * mm, 10 * mm, f"第 {doc.page} 页")
        canvas.restoreState()

    doc = SimpleDocTemplate(
        str(out),
        pagesize=A4,
        leftMargin=14 * mm,
        rightMargin=14 * mm,
        topMargin=14 * mm,
        bottomMargin=16 * mm,
        title="冲90第1周专项练习-打印版",
        author="Jeremy-Study",
    )
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)


def main() -> None:
    out = ROOT / "冲90-第1周-打印版.pdf"
    build_week1(out)
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
