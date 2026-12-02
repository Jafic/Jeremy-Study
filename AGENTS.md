# Agent 约定（Jeremy-Study）

## 数学专项练习

生成或更新 `Math/专项练习/` 下的练习时，**默认同时附带 A4 打印版 PDF**：

- Markdown 源：`冲90-第N周.md`（含答案，便于修订）
- 打印 PDF：`冲90-第N周-打印版.pdf`
  - A4，练习页与「家长专用答案页」分开
  - 字号适合三年级手写填空
  - 可用 `Math/专项练习/tools/make_print_pdf.py` 生成（依赖 `reportlab`）

打印版运算符优先用 ASCII：`+ - x /`，避免部分中文字体缺数学符号导致减号空白。
