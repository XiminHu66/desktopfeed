# DesktopFeed

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

Windows 便携桌面侧栏。把按日期安排的提醒、常驻便签、自选行情和可选天气放在屏幕边缘。首次打开默认靠右，宽 348 像素。

[下载 Windows 版](https://github.com/XiminHu66/desktopfeed/releases/latest) · [浏览器交互演示](https://ximinhu66.github.io/desktopfeed/) · [Windows 实机录像（6 秒）](https://ximinhu66.github.io/desktopfeed/sidebar.mp4)

![浏览器预览中的日期提醒、常驻便签和样例行情](evidence/demo-1280.png)

## 在 Windows 上开始使用

1. 使用 Windows 10 或 11 x64，显卡驱动需支持 OpenGL 2.0。点上方**下载 Windows 版**，在 **Assets** 中选择 `DesktopFeed-Windows-x64.zip`。
2. 将整个 ZIP 解压到可写目录，运行其中的 `DesktopFeed.exe`。无需管理员权限。0.5.0 版未签名。
3. 拖动标题栏移动窗口，双击标题栏贴边，拖边缘调整宽度。点置顶按钮可让侧栏保持在其他窗口上方。
4. 想先试界面，可以打开浏览器演示，切换宽度、添加提醒或编辑便签。演示数据保存在当前浏览器。上方实机录像展示 Windows 窗口操作。

## 设置提醒、便签和数据源

1. **安排提醒。** 在**菜单 → 本地日历**选日期，添加提醒，填写标题，点**保存提醒**。回到对应日期即可查看；**全部提醒**可跨日期查看。
2. **写常驻便签。** 点侧栏的**常驻便签**直接输入。它会跨日期保留，重启后仍可查看。
3. **接入行情。** 默认离线行情固定在美东时间 2026-12-09 16:00。要看自己的自选股，在**菜单 → 窗口与数据设置**选 **Twelve Data**，输入 API key，点**保存密钥**，再输入股票代码并点**加入自选**。查看价格时留意来源及最后成功读取时间，涨跌幅相对昨收。覆盖范围、延迟和配额取决于订阅方案。
4. **启用天气。** 在**菜单 → 天气设置**选择预设城市，或填写城市名、纬度和经度，点**确认启用天气**。天气默认关闭，启用后才向 Open-Meteo 请求预报。

## 更新、备份与迁移

**更新。** 在**菜单 → 检查更新**查看稳定版。手动更新时先退出程序，再将新版解压到新目录。保留旧程序目录和升级前的数据备份，以便回退。

**备份。** 退出程序，将 `%LOCALAPPDATA%\DesktopFeedPublic` 粘贴到资源管理器地址栏，复制整个目录。恢复时退出程序，将备份放回同一位置。API key 由 Windows DPAPI 按当前用户保护，迁移到其他账户或电脑后请重新输入。

**从旧版 DesktopFeed 导入。** 退出两个程序，备份公开版数据。在含 `import_settings.py` 的目录打开 PowerShell。安装 Python 后执行下方命令，迁移自选、提醒、便签和布局。重新输入行情密钥并刷新报价。

```powershell
py import_settings.py "$env:LOCALAPPDATA\DesktopFeed\settings-v1.json"
```

## 常见问题

**双击后立即退出。** 确认已完整解压 ZIP，再更新显卡驱动。Windows 虚拟机需要可用的 OpenGL 实现。

**行情一直不变。** 查看所选来源、密钥、最后成功读取时间和服务配额。在**菜单 → 数据来源与记录**查看来源信息。

**卸载。** 在设置中关闭开机启动，退出后删除解压目录。需要保留提醒和便签时，请保留用户数据目录。

## 在 Windows 上构建与测试

安装 Git、rustup、Visual Studio 2022 的「使用 C++ 的桌面开发」工作负载、Windows SDK 和 Python 3.11+。在 PowerShell 执行，最后一行输出本地安装包的校验值。

```powershell
git clone https://github.com/XiminHu66/desktopfeed.git
cd desktopfeed
cargo test --locked
cargo build --release --locked
py -m unittest test_migration
py package.py target/release/desktop-feed.exe release
Get-FileHash release/DesktopFeed-Windows-x64.zip -Algorithm SHA256
```

本地预览网页可运行 `py -m http.server 8000 --directory web`，再打开 <http://localhost:8000>。

[更新记录](CHANGELOG.md) · [Apache 2.0 许可证](LICENSE) · [第三方声明](NOTICE.md)
