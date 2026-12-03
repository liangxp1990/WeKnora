# LOGO 替换台账

产品自有 LOGO 为「墨滴精灵」（AI 生成 IP 形象，无文字），主图 `source-a2.png`。
所有派生资产由 `derive.py` 一次生成，改主图后重跑 `python3 docs/brand/derive.py` 即可全量更新。

## 选定与来源

- 选定：候选 A2（青绿水滴 + 白色脸部，暖奶油底），2026-12-03 由 Token Plan 图像 API（qwen-image-3.0-pro，1536×1536）生成。
- 备选归档：`docs/brand/candidates/a1.png – a6.png`（A1 蓝白 / A3 藏蓝天蓝 / A4 靛蓝珊瑚 / A5 蓝灰薄荷 / A6 深蓝琥珀）。
- 主图：`docs/brand/source-a2.png`（与 candidates/a2.png 相同）。生成提示词要点：极简可爱水滴 IP 形象、4–7 个大基本形、恰好三色（青绿 白 奶油底）、无文字无水印、1:1。

## 已替换文件（合并主分支时按此表处理）

| # | 文件 | 用途 | 动作 | 合并冲突处理 |
|---|---|---|---|---|
| 1 | `frontend/src/assets/img/weknora.png` | 侧边栏与登录页 LOGO（400×126 透明画布，形象靠左） | 替换；文件名保持上游原名，引用代码不动 | 保留我方版本；上游若改引用处 CSS 需重看尺寸 |
| 2 | `frontend/public/favicon.ico` | 浏览器标签图标（16/32/48 三档） | 替换 | 保留我方版本 |
| 3 | `cmd/desktop/build/appicon.png` | 桌面客户端应用图标（1024，白色圆角卡 + 形象） | 替换 | 保留我方版本 |
| 4 | `docs/images/logo.png` | README 与文档站 LOGO 源（945×650 透明，形象居中） | 替换；文件名不变 | 保留我方版本；上游 `misc/intro-video/make-logos.py` 按旧文字标裁剪设计，勿再运行（会覆盖 5 号文件） |
| 5 | `misc/intro-video/assets/logo-light.png` `logo-dark.png` | 宣传视频素材（945×238 透明居中，两版同图） | 替换 | 保留我方版本；见 4 号的 make-logos.py 警告 |
| 6 | `frontend/src/components/menu.vue` | 暗色模式 LOGO 反色过滤器删除（彩色 LOGO 会被滤成深色）、`alt` 改中性 | 局部修改 | 上游若恢复 `filter: invert(1)` 相关规则，需再次删除 |
| 7 | `frontend/src/views/auth/Login.vue` | 同 6：删除 `.header-logo .logo-image` 的暗色过滤器、`alt="WeKnora"` 改为 `alt="logo"` | 局部修改 | 同 6 |
| 8 | `cmd/desktop/wails.json` | 桌面端打包信息去品牌：应用名 `WeKnora Lite` 改 `Lite`，`companyName Tencent`、版权与描述改中性 | 局部修改 | 上游若改动这些字段，保留我方；正式定名后在此处填最终产品名 |
| 9 | `cmd/desktop/build/darwin/Info.plist` | macOS 麦克风权限弹窗文案 `WeKnora uses the microphone…` 改 `Lite uses…` | 局部修改 | 同 8 |
| 10 | `scripts/package-mac-app.sh` | 打包脚本 APP_NAME `WeKnora Lite` 改 `Lite`，注释去品牌；产物 `dist/Lite.app` | 局部修改 | 上游若改此脚本，保留我方 APP_NAME 后再合并其逻辑改动 |
| 11 | `.env.lite.example` | 注释中的 `~/Library/Logs/WeKnora Lite/`、`Application Support/WeKnora Lite/` 等路径文案改 `Lite`；打包时此文件被复制为应用内 `.env` | 局部修改 | 同 10 |

合并原则：上表文件冲突一律保留我方版本（`git checkout --ours <file>`），然后重跑 `derive.py` 并目视核对。

## 验证记录（2026-12-03）

- 前端 dev server（vite 5173）实测：登录页亮色与暗色模式 LOGO 显示正常（渲染 120×38，无反色残留）；`/favicon.ico` 返回 200。
- 侧边栏按真实 CSS 尺寸（39px 行高 宽 108px）在亮暗两色底上目测清晰可辨。
- 桌面图标 1024 与 favicon 三档尺寸生成后已目视核对。
- 桌面端打包实测：`scripts/package-mac-app.sh` 产出 `dist/Lite.app`（带 `sqlite_fts5` 标签与版本信息，Resources 内含 config、`.env`、migrations、web）。应用正常启动：内嵌后端就绪并监听 localhost，API 鉴权与会话接口 200，日志落在 `~/Library/Logs/Lite/Lite.log`；包内 Info.plist 名称与标识符均为 `Lite`/`com.wails.Lite`；`Resources/iconfile.icns` 在 Dock 尺寸（128px）目视为白卡加墨滴形象。注意：直接 `wails build` 的裸产物缺 Resources 配置会启动 panic（`unsupported database driver`），必须用打包脚本或手工补齐 Resources。
- 未实测：真实登录后的完整侧边栏（weknora.elstgl.com 已关闭注册，需测试账号）；桌面窗口截图（无屏幕录制权限）。

## 尚未处理（品牌词但非 LOGO，后续任务）

- `frontend/public/weknora-widget.js`：文件名及内部 `WeKnora` 全局 API 名（10 处，对外嵌入接口，改名影响已部署的嵌入方，需与集成方协调版本）。
- 文档站首页（`website-docs/homepage/`）：`public/docs/_home/brand/weknora-original.png`（上游文字标副本）、`BRAND-ASSETS.md` 中的品牌表述、站内 favicon 副本；首页第三方 LOGO（采用者、模型厂商等）与上游无关，不动。
- README 徽章与标题中的品牌词；界面文案中的品牌词（i18n 资源）。
- 桌面端二进制内部标识符（不进 UI，但技术用户可见）：SQLite 文件名 `weknora.db`、文件目录 `~/.weknora`、健康检查值 `weknora-ok`、环境变量前缀 `WEKNORA_*`、Go 模块路径 `github.com/Tencent/WeKnora`（出现在 panic/崩溃堆栈里）。改名牵动代码与数据迁移，属代码级重命名任务，非 LOGO 范畴。
- 小程序仅有功能图标（知识库 会话 设置），无品牌 LOGO，不需要替换。
