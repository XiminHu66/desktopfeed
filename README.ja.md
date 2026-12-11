# DesktopFeed

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

日付指定のリマインダー、メモ、ウォッチリストの株価、任意の天気予報をまとめる Windows 用ポータブルサイドバーです。初期状態では画面右端に幅348ピクセルで表示されます。画面の表記は中国語です。

[Windows 版を入手](https://github.com/XiminHu66/desktopfeed/releases/latest) · [ブラウザーデモ](https://ximinhu66.github.io/desktopfeed/) · [Windows での操作動画（6秒）](https://ximinhu66.github.io/desktopfeed/sidebar.mp4)

![ブラウザー版のリマインダー、メモ、サンプル株価](evidence/demo-1280.png)

## Windows で使い始める

1. OpenGL 2.0 対応ドライバーを備えた Windows 10 または 11 の x64 環境を用意します。上の **Windows 版を入手** を開き、**Assets** から `DesktopFeed-Windows-x64.zip` を選びます。
2. ZIP 全体を書き込み可能なフォルダーに展開し、中の `DesktopFeed.exe` を起動します。管理者権限は不要です。バージョン 0.5.0 は未署名です。
3. タイトルバーをドラッグして移動、ダブルクリックで画面端に配置、端をドラッグして幅を変更します。ピンで最前面表示を切り替えられます。
4. 先に画面を試すならブラウザーデモで幅の変更、リマインダーの追加、メモの編集ができます。変更内容はそのブラウザーに保存されます。Windows 固有のウィンドウ操作は上の動画で確認できます。

## 初日の設定

1. **予定を登録する。** **菜单 → 本地日历**（メニュー → カレンダー）で日付を選び、リマインダーを追加します。件名を入力して **保存提醒** を押し、その日付を開いて確認します。**全部提醒** では日付をまたいで一覧できます。
2. **メモを残す。** サイドバーの **常驻便签** に直接入力します。日付が変わっても、アプリを再起動しても内容は残ります。
3. **株価を取得する。** 初期設定は米東部時間 2026-12-09 16:00 のオフラインサンプルです。**菜单 → 窗口与数据设置** で **Twelve Data** を選び、API キーを入力して **保存密钥** を押します。銘柄コードを入力し、**加入自选** で追加します。株価を見る際は取得元と最終取得時刻を確認してください。騰落率は前日終値比です。対象銘柄、遅延、利用枠は契約プランによります。
4. **天気を表示する。** **菜单 → 天气设置** で都市を選ぶか、都市名と緯度・経度を入力し、**确认启用天气** で確定します。天気は初期状態で無効です。有効にすると Open-Meteo から予報を取得します。

## 更新・バックアップ・移行

**更新。** **菜单 → 检查更新** で安定版を確認します。手動で更新する場合は終了してから新しい ZIP を別のフォルダーに展開します。元に戻せるよう旧フォルダーと更新前のバックアップを保管してください。

**バックアップ。** 終了後、エクスプローラーのアドレスバーに `%LOCALAPPDATA%\DesktopFeedPublic` と入力し、フォルダー全体をコピーします。復元時は終了して同じ場所に書き戻します。API キーは Windows DPAPI でユーザーごとに保護されます。別のユーザーや PC への移行後は再入力してください。

**旧版からの移行。** 両方のアプリを終了し、公開版のデータをバックアップします。Python を用意し、`import_settings.py` のあるフォルダーで PowerShell を開いて以下を実行します。銘柄、リマインダー、メモ、配置をコピーできます。移行後に API キーを再入力し、株価を取得してください。

```powershell
py import_settings.py "$env:LOCALAPPDATA\DesktopFeed\settings-v1.json"
```

## 困ったとき

**起動直後に閉じる。** ZIP 全体を展開したことを確認し、グラフィックスドライバーを更新します。Windows 仮想マシンでは動作する OpenGL 実装が必要です。

**株価が変わらない。** 配信元、キー、最終取得時刻、利用枠を確認します。**菜单 → 数据来源与记录** で取得元の情報を参照できます。

**アンインストール。** 設定で自動起動を無効にし、終了後に展開先フォルダーを削除します。リマインダーとメモを保管する場合はユーザーデータを残してください。

## Windows でのビルドとテスト

Git、rustup、Visual Studio 2022 の「C++ によるデスクトップ開発」、Windows SDK、Python 3.11 以上を用意します。PowerShell で以下を実行します。最後のコマンドは生成した ZIP のチェックサムを表示します。

```powershell
git clone https://github.com/XiminHu66/desktopfeed.git
cd desktopfeed
cargo test --locked
cargo build --release --locked
py -m unittest test_migration
py package.py target/release/desktop-feed.exe release
Get-FileHash release/DesktopFeed-Windows-x64.zip -Algorithm SHA256
```

ブラウザーデモをローカルで試すには `py -m http.server 8000 --directory web` を実行し、<http://localhost:8000> を開きます。

[変更履歴](CHANGELOG.md) · [Apache License 2.0](LICENSE) · [第三者の権利表記](NOTICE.md)
