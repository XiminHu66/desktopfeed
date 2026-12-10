# 候选版验收

基线为 Rust DesktopFeed 0.5.0，eframe 0.33.3。保留原生吸附、行情、日期提醒、便签、DPAPI 和手动触发的更新流程。公开版独立存储、注册开机启动、使用互斥锁及更新渠道；样例无需网络和用户凭据。

|项目|实测环境|结果|
|---|---|---|
|Rust 测试|Linux x64，Rust 1.100.1|20 通过，1 项需要外部历史行情夹具，默认跳过|
|静态检查|Linux x64|cargo fmt、cargo clippy --locked --all-targets -- -D warnings|
|迁移脚本|Python 3.12|中文路径、旧配置保留、备份、重复导入通过|
|Windows 目标构建|Linux 交叉编译 x86_64-pc-windows-gnu|PE32+ GUI，release 构建，ZIP 内读取及 SHA-256 核对通过|
|桌面和移动演示|Chromium，1280px / 390px|便签、提醒、重置、宽度、模拟断网、重载持久化和溢出检查通过|

浏览器截图位于本目录。当前候选包未签名。Windows 本机启动、中文路径、DPI/多屏、睡眠、真实桌面录屏、在线更新及回滚、30 分钟和两个工作日的资源采样待实测。measure.ps1 可导出 CPU 与工作集 CSV。验证后再填写实测数值。

本次 Windows GNU 候选 ZIP 的 SHA-256 为 `da295220833f322cf64f05f0f06434811485ce1454dd4dfa7632fd8b1db7e54c`。Windows MSVC CI 重新构建的发行包将生成自己的校验和。

## 正式发行补验 · 2026-12-10

- [Windows CI](https://github.com/XiminHu66/desktopfeed/actions/runs/48672123525) 已通过，覆盖 Rust 测试、格式检查、Clippy、Python 迁移及更新失败和回滚演练。
- [发行流水线](https://github.com/XiminHu66/desktopfeed/actions/runs/48671747934) 在 Windows MSVC 构建并发布 v0.5.0。下载的 ZIP 通过解压校验，SHA-256 为 `3ca3774233db73bd7bb0f6401fb56324e1c40e1c644caf39dfe9475d5e0adb1a`。
- [便携包首开](https://github.com/XiminHu66/desktopfeed/actions/runs/48672511549) 验证中文带空格路径。云主机默认驱动缺少 OpenGL 2.0；安装 Mesa 软件 OpenGL 后，原生窗口可响应。
- [原生窗口操作](https://github.com/XiminHu66/desktopfeed/actions/runs/48672890610) 使用实际发行 EXE 的预览模式，核验了原生置顶标志、拖宽及双击贴边后的窗口坐标。[操作录像](../web/sidebar.mp4) 隐去了应用之外的测试机背景。
- 物理双屏、150% DPI、休眠恢复及两个工作日常驻性能尚未验收。
