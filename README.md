# DesktopFeed
[交互预览](https://ximinhu66.github.io/desktopfeed/) · [Windows x64 下载](https://github.com/XiminHu66/desktopfeed/releases/download/v0.5.0/DesktopFeed-Windows-x64.zip)

Windows 桌面侧栏。默认靠右，宽 348 像素。拖动标题区移动窗口，双击吸附，拖边缘调宽，在菜单切换置顶或退出。日期提醒按日历显示，常驻便签会保留到下次启动。

## 安装和使用
Windows 10/11 x64，需支持 OpenGL 2.0 或更高版本的图形驱动。将 ZIP 完整解压到可写目录，打开 DesktopFeed.exe，无需管理员权限。v0.5.0 发行包未签名。若双击后立即退出，先更新显卡驱动；无硬件加速的 Windows 虚拟机需要单独提供兼容的 OpenGL 实现。发行包已在使用 Mesa 软件 OpenGL 的 Windows runner 上验证窗口可响应。样例行情离线可读，固定时间为 2026-12-09 16:00 ET。表格中的百分比相对昨收。菜单的设置可切换至 Twelve Data，并填写自己的 API key；其数据权限、延迟和配额依订阅而定。天气默认关闭，设置位置后才向 Open-Meteo 请求预报。

## 设置、迁移与恢复
设置和缓存独立存于 `%LOCALAPPDATA%\DesktopFeedPublic`，程序可移动，数据按 Windows 用户保存。密钥在该用户的 DPAPI 保护下保存。迁移前退出两个程序，备份公开版数据目录。运行 `py import_settings.py "$env:LOCALAPPDATA\DesktopFeed\settings-v1.json"` 可复制迁移自选、提醒、便签和窗口布局；相同输入可重复导入，覆盖前保留带时间戳的备份。重新录入 API 密钥。旧行情缓存应由新数据源重新建立。

关闭程序并复制整个数据目录即可备份。退出后覆盖回相同目录即可恢复。文件更新先写临时文件，再原子替换；读取损坏时尝试 .bak。卸载时先关闭开机启动，退出，删除解压目录。若需清除数据，再删除上述用户数据目录。

## 构建和更新
安装 Rustup 及 Visual Studio 2022 C++ Desktop 工作负载和 Windows SDK，在仓库根目录执行：
```powershell
cargo test --locked
cargo build --release --locked
python package.py target/release/desktop-feed.exe release
Get-FileHash release/DesktopFeed-Windows-x64.zip -Algorithm SHA256
```
打包需要 Python 3.11+。工具链和依赖分别固定在 rust-toolchain.toml 与 Cargo.lock。菜单可手动检查此仓库的稳定 Release；更新前检查 HTTPS 来源、体积及 GitHub 提供的 SHA-256，再由更新进程替换。手动升级时退出程序并另行解压新版，保留原目录。回滚时运行保留的上一版并恢复升级前的数据备份。首次公开发行尚无既有公开版可回退。

## 浏览器预览
运行 `python -m http.server 8000 --directory web`。示例数据仅存于浏览器本地，预览支持改宽、提醒、编辑便签、断网模拟和重置。Pages 发布源设为 GitHub Actions；推送 main 运行网页测试和部署，v0.5.0 标签触发 Windows 发行构建。发布前用普通 Windows 用户在双屏 100% / 150% DPI 测试，并记录 30 分钟空载和两天常驻的资源数据。候选版实测记录见 evidence。
