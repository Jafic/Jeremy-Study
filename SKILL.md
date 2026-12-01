---
name: smartedu-pdf-download
description: Download textbook/document PDFs from 国家中小学智慧教育平台 (smartedu.cn) using the logged-in in-app browser. Use when the user gives a ppt.basic.smartedu.cn or basic.smartedu.cn link and asks to download the PDF/教材/课本/文档, or says 下载智慧教育平台教材/电子课本. Obtains private-bucket signed download URLs via the platform's own SDK; public CDN direct links no longer work.
argument-hint: <smartedu-viewer-url>
---

# Smartedu 教材 PDF 下载

## Overview

从智慧教育平台文档播放器链接（`ppt.basic.smartedu.cn/#/view?...fileId=<uuid>...`）下载原始 PDF。依赖内置浏览器中已登录的平台账号；通过页面自身 SDK 获取限时签名下载地址，在页面内取回字节并经本地回环服务落盘。全程不把 token/policy/签名 URL 带出浏览器。

## 前置条件

1. 需要 browser-use MCP 工具与内置浏览器。
2. 登录态：导航到目标链接后若停在 `auth.smartedu.cn/uias/login`，请用户在 Qoder 内置浏览器面板中登录（手机号+验证码），登录后继续。
3. 保存位置默认会话工作目录下 `downloads/`，用户指定其他位置则从其指定。

## 标准流程

1. **解析 fileId**：从 URL 取 `fileId`（36 位 uuid）。
2. **挂钩子并加载**：读取 `scripts/hook.js` 内容，作为 `navigate_page` 的 `initScript` 传入，`type: "url"`。**必须在 `#` 前加缓存破坏参数**（如 `https://ppt.basic.smartedu.cn/?cb=<时间戳>#/view?...`），否则同 URL 导航不产生新文档、initScript 不执行。等待约 8–10 秒。
3. **提取元数据**：用 `evaluate_script` 执行 `scripts/extract_meta.js`，得到 `{title, path, md5, size, format, userId}`。`path` 形如 `/ndr_xxx/esp/assets/<uuid>.pkg/<文件名>.pdf`。若返回 `NO_META`，再等几秒重试；仍失败则检查登录态。
4. **取令牌并抓取 PDF**：读取 `scripts/fetch_pdf.js`，把 `__PATH__`、`__USER_ID__` 替换为第 3 步的 `path`、`userId`，用 `evaluate_script` 执行。成功返回 `FETCH_OK size=<字节> type=application/pdf`，blob 存于页面 `window.__blob`。size 应等于元数据 size。
5. **落盘**：后台运行 `python <skill>/scripts/save_server.py "<输出文件绝对路径>" 8765`；再执行 `scripts/post_blob.js`（替换 `__PORT__`），返回 `SERVER_SAID OK` 即保存完成，服务自动退出。文件名建议用 title 净化后的中文名。
6. **校验**：核对文件字节数 == 元数据 size；Windows 用 `certutil -hashfile "<file>" MD5` 核对 == 元数据 md5；`head -c 8` 应为 `%PDF-1.x`。三者一致才交付。

## 关键陷阱（均已实测）

- **公开 CDN 直链已失效**：`r1/r2/r3-ndr.ykt.cbern.com.cn/edu_product/esp/assets*/<id>.pkg/pdf.pdf` 全部 403（含公开教材），不要尝试。预览图（`.t/.../transcode/image/N.jpg`）虽可公开访问，但不要用它拼 PDF。
- **`v=` 时间戳必须一致**：`getDocumentToken` 的 `params` 与下载 URL 末尾的 `v=` 必须是同一个值，否则 401。`fetch_pdf.js` 已保证。
- **token/policy 不做 encodeURIComponent**：只对 `path` 编码；token/policy 原样拼接（平台前端如此实现），重新编码会 401。
- **不要直接 fetch doc-center 接口**：需要 MAC 签名，普通 fetch 报 `Failed to fetch`。必须走 webpack 模块 trick 调用页面 SDK 的 `getDocumentToken`（`fetch_pdf.js` 已实现）。
- **不要单独打开 resource-ugc-web 播放器**：脱离父页面 postMessage 握手是空白页。
- **initScript 只在新文档加载时执行**：reload 或同 URL hash 导航都不触发；务必加/换 query 参数。`evaluate_script` 装的钩子会随刷新丢失。
- **保密**：token、policy、签名 URL 只存页面 window 变量，不回传到对话、不写入文件（用户硬性约束）。字节经 `127.0.0.1` 回环传输。
- 下载主机固定 `https://cdncs.ykt.cbern.com.cn/v0.1/download`；`userId` 用元数据 `source_uc_id`（UC 账号 id），不是 doc-center 内部 `current_user_id`。

## 故障排查

- `NO_FN`：平台前端改版，webpack 模块导出名变化。重新下载 `https://ppt.basic.smartedu.cn/js/app.<hash>.js`，grep `getDocumentToken` 确认导出与调用参数（tokenType `DOWNLOAD_PATH`），更新 `fetch_pdf.js`。
- `HTTP 401`：检查 v 一致性、token/policy 是否被编码、path 是否与令牌请求完全一致、令牌是否过期（expire_at 毫秒时间戳）。
- `HTTP 403/404`：path 前缀剥离不完整（应去掉 `cs_path:`、`${ref-path}`、`https://cdncs.ykt.cbern.com.cn/v0.1/static`）。
- 端口占用：换端口并同步替换 `post_blob.js` 的 `__PORT__`。
- 非 PDF 文档（format 为 pptx/docx 等）：同一流程取回的是源文件，扩展名按 `format` 命名。

## Resources

- `scripts/hook.js` — initScript：捕获 `/c/document/` XHR 完整响应到 `window.__cap`。
- `scripts/extract_meta.js` — 从捕获的元数据提取源文件 path/md5/size/userId/title。
- `scripts/fetch_pdf.js` — webpack trick 调 SDK 取 DOWNLOAD_PATH 令牌，页面内 fetch PDF 为 blob（占位符 `__PATH__`、`__USER_ID__`）。
- `scripts/post_blob.js` — 把 `window.__blob` POST 到本地服务（占位符 `__PORT__`）。
- `scripts/save_server.py` — 一次性本地落盘服务，参数 `<out_path> [port]`，成功打印 `SAVED <bytes> <path>` 后退出。