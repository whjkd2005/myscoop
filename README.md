# Generic scoop bucket

❗❗🎉 Repository was converted into Template. See [blog](https://github.blog/2019-06-06-generate-new-repositories-with-repository-templates/?utm_campaign=1559837005&utm_medium=social&utm_source=twitter&utm_content=1559837005) for more information. 🎉❗❗

In this repository you will find everything you need to know about creating custom bucket with appveyor support.

- [Files and helpers](#files-and-helpers)
    - [`bucket` Folder](#bucket-folder)
    - [`bin` Folder](#bin-folder)
    - [`Bucket.Tests.ps1` File](#buckettestsps1-file)
    - [`.vscode` Folder](#vscode-folder)
    - [`.github` Folder](#github-folder)
    - [`config files`](#config-files)
- [How to use and adopt this bucket](#how-to-use-and-adopt-this-bucket)

## Files and helpers

### `bucket` Folder

- All manifests belong here
- `.gitkeep` file could be removed after you push your first manifest

### `bin` Folder

Scripts which will save you time while debuging and writing manifests.
If you need help how to use them just run `Get-Help .\bin\<BINARY>.ps1`.

### `Bucket.Tests.ps1` File

- Test which are executed inside Appveyor pipeline
- Could be configured as `pre_commit` hook

### `.vscode` Folder

Contains all syntax highlighting, code formating, manifest creating tools you could use.

- Extensions
    - All extensions which will save your time while writing manifests are in recommended sections
    - You will be notified about installing them when you open project
- Settings
    - All settings are set to be compatible with Appveyor pipeline and upstream (official) repositories
        - No need to worry about formating restrictions between repositories.
- Code snippets
    - > Code snippets are templates that make it easier to enter repeating code patterns, such as loops or conditional-statements.
    - You could use workspace wide code snippets for speed up manifest creating
    - While editing json file write partitial name of snippet and press `tab`
    - Available Json snippets:
        - `app`
            - Create default manifest structure
        - `appArch`
            - Create default manifest structure with full acrchitecture
        - `arch`
            - Create only architecture property with 64bit and 32bit
        - `upAr`
            - Create autoupdate property with architecture
        - `persistCheck`
            - Installer / pre_install script for checking if file is already persisted or need to be created

### `.github` Folder

GitHub repository configuration.

- `workflows` folder
    - Linux (legacy) version [GitHub Actions](https://github.com/features/actions) configuration for automatic issue/PR/updates handling.
    - Windows version of actions could be used for better and future proof implementation (see <https://github.com/Ash258/Scoop-GithubActions/tree/main-win> for updated configs)
- `CODEOWNERS`
    - Pull requests will request review for users defined in this file
- `PULL REQUEST TEMPLATE`
    - Prefilled pull request types with proper titles
- `ISSUE TEMPLATE`
    - The most used issue templates for users to select and prefilled with required information and labels

### `config files`

- `.appveyor.yml`
    - Definition of Appveyor CI pipeline
- `.editorconfig`
    - Universal configuration file, compatible with all types of editors
    - Defines how files should look
- `.gitattributes`
    - Simplifying line endings for git
    - No need to configure `auto.clrf` setting on each clone or new workspaces
- `Bucket.Tests.ps1`
    - Test which are executed inside Appveyor pipeline
    - Could be configured as `pre_commit` hook

## How to use and adopt this bucket

1. Click on `Use this template` to create new repository in your account with same files
1. Open project settings and **give your bucket in new name**
1. Add proper description of repository
    - Information about what type of manifests could be found here
1. Add `scoop-bucket` tag for repository
    - Your manifests will be automatically available at <https://scoop-docs.now.sh/apps/>
1. Enable appveyor CI/CD
    1. Register / Login to [Appveyor](https://ci.appveyor.com/login)
    1. Click `New Project`
    1. From Left Panel, choose your source control variant (Github)
    1. From Right Panel, choose repository with bucket and click `+ Add`
    1. 🎉 Project created and ready to build 🎉
    1. Get Badge URL
        1. Open Appveyor Project settings
        1. Navigate to Badges
        1. Copy `Branch Sample markdown code` snippet for further usage
            - Only master branch is better, since you can freely test in other branches and do not mystificate users
            - [You could use alternative styles](https://shields.io/category/build#styles)
1. Clone project into some folder
    - `git clone git@github.com:USER/REPO.git MyAwesomeBucket`
    - or
    - `git clone https://github.com/USER/REPO.git MyAwesomeBucket`
1. Open vscode with this clone
    - `code MyAwesomeBucket`
1. _[optional]_ Configure remote repository
    1. `git remote add 'upstream' 'https://github.com/Ash258/GenericBucket.git'`
    - This step will allow you to synchronize changes with this template repository
    - If some changes are pushed into this repository and you want to reflect them into your bucket, you can simply do something like:
        - `git fetch --all`
        - `git checkout -B upstream-master -t upstream/master`
        - Do changes
        - `git merge master` or create PR in github
1. Create proper README.md
    1. [Open this README in the browser for reference](https://github.com/Ash258/GenericBucket/tree/master/README.md)
    1. Open `README.template.md`
    1. Replace all `%%templatestring%%` with real and according values
        1. Replace appveyor status badge with yours
            - See: <https://appveyor.com/docs/status-badges/>
    1. Override this README with completed `README.template.md`
    1. Remove template `README.template.md`
1. Repository tweaks
    1. Open `.github\CODEOWNERS` and change `@Ash258` to desired github username
    1. Actions
        1. Open each file in `.github\workflows` and change `youremail@email.com` with your email
        1. Visit <https://github.com/Ash258/Scoop-GithubActions> for more information
1. 🎉🎉 Everything set. High quality and automated bucket is ready for new users 🎉🎉

## 应用清单

| Name | Version | Description |
| :--- | :--- | :--- |
| arcmd | 0.9.2 | ArcMD：开源 Markdown 编辑器（原生 MyGo） |
| argus | 0.8.0 | 现代 Windows 任务管理器 · A modern task manager for Windows, built with Rust and GPUI Kit. |
| Arke | 0.13.2 | A file explorer for Windows that never freezes |
| astragram | 7.5.2.3 | An enhanced version of a modern and aesthetically pleasing Telegram client |
| bilibili-downloader | 0.9.0 | BiliFlow（bilibili-downloader）：B 站视频下载、直播录制与本地归档工具，支持批量下载、断点续传、字幕与弹幕（Python + PySide6） |
| bilibili-linux | 1.21.0-1 | 基于哔哩哔哩官方客户端移植的Linux版本 支持漫游 |
| ceru-music | 2.8.0 | 澜音是一个跨平台的音乐播放器应用，支持基于合规插件获取公开音乐信息与播放功能 |
| deepseek-harness-uncensored | 2026.12.15.4 | DeepSeek Harness Uncensored（DSHU）：基于 DeepSeek Harness 的桌面智能体工作台（内置破甲提示词，含软件开发 / 网络安全 / 逆向 / 写作模式） |
| easytier-eui | 2.7.020604 | EasyTier EUI - EasyTier graphical user interface |
| finallyshell | 0.6.0 | 原生 SSH/SFTP 桌面客户端，采用类似 FinalShell 的布局 |
| gtweak | 5.5.8 | Portable tool for Windows setup, optimization and customization |
| hydra | 1.2.0 | A fast, resilient, multi-source file retriever and download engine. |
| markstack | 1.2.14 | 墨栈 MarkStack：中文优先、中英双语的原生 Markdown 编辑器（Go + Viva，零 WebView、本地优先） |
| md3Music | 6.5.0 | 基于酷狗音乐 API 的 Material 3 音乐播放器 |
| melodia | 2.5.5 | Melodia：参考 Spotify UI 构建的现代化第三方音乐客户端，支持网易云与酷狗音源（Kotlin Multiplatform + Compose Desktop） |
| misterdownloadmanager | 0.6.0 | Open-source download manager for Windows |
| moekoe-music | 1.7.3 | 一款开源简洁高颜值的酷狗第三方客户端 / An open-source, concise, and aesthetically pleasing third-party client for KuGou |
| morz | 0.1.18 | Markdown knowledge management editor with bidirectional links and knowledge graph |
| motty | 0.4.82 | Native SSH client with SFTP, port forwarding, VNC/RDP, AI assistant and MCP |
| mpv-yaozhi | 1.1.7-2 | mpv-Yaozhi 高画质中文交互整合版 mpv 播放器 |
| mydouyin | 0.3.18 | 开源原生抖音及红果短剧桌面客户端（Go + MyGo，非 Electron；七合一视频模式） |
| mygo-music | 0.1.27 | 原生桌面音乐播放器，支持通过插件扩展音乐服务 |
| nomo | 0.7.9 | Nomo 是一款所见即所得、即时渲染、无干扰的 Markdown 编辑器 |
| omp-studio | 0.2.18 | OMP Studio - Oh My Pi Studio (desktop console for oh-my-pi) |
| openreadest | 0.9.105 | OpenReadest 是基于 Readest 的非官方分支，专注于保留本地阅读功能，同时增加 WebDAV 同步支持，专为私有云或自托管 WebDAV 场景设计 |
| pebrel | 2.6.81 | AI 原生、GPU 加速的 Windows 终端模拟器，支持 SSH、会话持久化、分屏和 AI CLI 工作流 |
| pure-readest | 0.0.6 | Pure Readest ebook reader |
| quillite-markdown | 3.4.0 | 轻量、本地优先的 Markdown 阅读器与编辑器 |
| reims-go | 0.3.0 | Reims-Go：在 x64 Windows 上运行带 GPU 加速（Vulkan→Metal）的 macOS 虚拟机的一体化启动器（Go + Wails，集成 reims-vgpu） |
| rtm | 0.7.1 | A fast replacement for the Windows Task Manager, with a live meter in the taskbar |
| siyuan-patch | 3.9.0 | 思源笔记本地VIP (功能特性)(第三方 S3 数据同步) |
| sodam | 0.4.3 | SodaM - 基于 GPUI + libresoda 的原生汽水音乐客户端 |
| splayer-next | 1.2.1 | 一款简洁而精致的多平台桌面音乐播放器 |
| super-clash | 1.7.0 | Super Clash：基于 Clash Verge Rev 与 Mihomo 内核的桌面分流客户端，可按应用与网站指定各自的网络出口（Tauri + Rust） |
| TurboBrowser | 158.0.8127.94 | Turbo Browser |
| vellora | 0.4.2 | A Markdown reader and editor for Windows and Linux |
| vivapad | 1.1.7 | 轻量、快速的跨平台原生文本与日志编辑器 |
| Winc | 0.3.601 | A lighter, faster, more comfortable desktop editor |
| winhance | 26.12.09 | Windows debloat, optimization and customization utility |
| winshun | 0.96.0 | Win顺 (WinShun): instant file, folder and content search ｜ 文件、文件夹与内容搜索 |
| YesPlayMusic | 3.1.1 | 高颜值的第三方网易云音乐播放器 |
| yourown-live | 0.1.23 | 跨平台直播观看平台，支持虎牙 / 斗鱼 / B站 / 抖音，纯净直连无广告 |
| yuyue | 0.3.0 | 语阅 Yuyue：读书、听书的本地阅读器（WinUI 3 / .NET；支持 EPUB / PDF / TXT / MOBI / AZW3 与有声书，书和笔记都保存在本地） |
