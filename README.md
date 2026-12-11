# DesktopFeed

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

A portable Windows sidebar for dated reminders, a persistent note, watchlist quotes and optional weather. It opens at the right edge of the screen, 348 pixels wide. The interface is in Chinese.

[Windows download](https://github.com/XiminHu66/desktopfeed/releases/latest) · [Interactive browser demo](https://ximinhu66.github.io/desktopfeed/) · [Windows recording (6 s)](https://ximinhu66.github.io/desktopfeed/sidebar.mp4)

![Browser preview with a reminder, note and sample watchlist](evidence/demo-1280.png)

## Start on Windows

1. Use Windows 10 or 11 x64 with an OpenGL 2.0-capable graphics driver. Open **Windows download** above and choose `DesktopFeed-Windows-x64.zip` under **Assets**.
2. Extract the whole ZIP to a writable folder and launch `DesktopFeed.exe` inside it. Administrator access is unnecessary. Version 0.5.0 is unsigned.
3. Drag the title bar to move the sidebar, double-click the title bar to dock it and drag an edge to change its width. Use the pin control to keep it above other windows.
4. To try the layout before downloading, open the browser demo. Change the panel width, add a reminder or type a note. Demo edits stay in that browser. The linked recording shows the native window controls.

## Set up your first day

1. **Schedule a reminder.** From **菜单 → 本地日历** (menu → calendar), choose the date, add the reminder, enter its title and select **保存提醒**. Return to that date to see it. Use **全部提醒** to review tasks across dates.
2. **Keep a note.** Click the **常驻便签** field on the sidebar and type a note. It persists across dates and launches.
3. **Connect quotes.** The default offline sample is dated 2026-12-09, 16:00 ET. For your own watchlist, open **菜单 → 窗口与数据设置**, select **Twelve Data**, enter your API key and click **保存密钥**. Enter a symbol and choose **加入自选**. Check the source and last successful fetch before reading a price. Percentage change is relative to the previous close. Provider coverage, delay and quotas depend on your plan.
4. **Enable weather.** In **菜单 → 天气设置**, choose a city preset or enter a city name, latitude and longitude. Confirm with **确认启用天气**. Weather is off by default; enabling it requests a forecast from Open-Meteo.

## Update, back up or migrate

**Update.** Use **菜单 → 检查更新** for stable releases. For a manual upgrade, exit the app and extract the new ZIP into a separate folder. Keep the old folder and a data backup for rollback.

**Back up.** Exit the app, paste `%LOCALAPPDATA%\DesktopFeedPublic` into the File Explorer address bar and copy the entire directory. To restore, exit and copy the backup to the same location. The API key is protected by Windows DPAPI for the current user. Enter it again after moving to another account or PC.

**Import legacy DesktopFeed settings.** With both apps closed and your public-edition data backed up, open PowerShell in the folder containing `import_settings.py`. With Python installed, run the command below to copy watchlist, reminders, note and layout. Re-enter the provider key and fetch quotes again.

```powershell
py import_settings.py "$env:LOCALAPPDATA\DesktopFeed\settings-v1.json"
```

## Troubleshooting

**Window closes immediately.** Confirm you extracted the ZIP and update the graphics driver. A Windows VM needs a working OpenGL implementation.

**Quotes look stale.** Check the selected provider, key, last successful fetch and quota. **菜单 → 数据来源与记录** shows source information.

**Uninstall.** Disable launch at startup in settings, exit and remove the extracted folder. Keep the user data directory if you want to preserve your reminders and notes.

## Build and test on Windows

Install Git, rustup, Visual Studio 2022 Desktop development with C++, the Windows SDK and Python 3.11+. In PowerShell run the following. The final command prints the checksum of your local package.

```powershell
git clone https://github.com/XiminHu66/desktopfeed.git
cd desktopfeed
cargo test --locked
cargo build --release --locked
py -m unittest test_migration
py package.py target/release/desktop-feed.exe release
Get-FileHash release/DesktopFeed-Windows-x64.zip -Algorithm SHA256
```

To run the browser preview locally, use `py -m http.server 8000 --directory web` and open <http://localhost:8000>.

[Release notes](CHANGELOG.md) · [Apache License 2.0](LICENSE) · [Third-party notices](NOTICE.md)
