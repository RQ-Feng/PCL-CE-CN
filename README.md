**简体中文** | [English](README-EN.md) | [繁體中文](README-ZH_TW.md)

> [!IMPORTANT]
> 本仓库是 [PCL Community Edition (PCL CE)](https://github.com/PCL-Community/PCL-CE) 的 Fork 修改版，已移除中国大陆地区限制。
> 版本随上游更新，仅在本仓库 GitHub Releases 发布，不提供 Mirror 酱等其他下载渠道。

<div align="center">

<img src="PCL.Launcher/Assets/Images/icon.svg" alt="Logo" width="80" height="80">

# PCL CE CN

![GitHub Release](https://img.shields.io/github/v/release/RQ-Feng/PCL-CE?label=release&logo=github&style=for-the-badge)
![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/RQ-Feng/PCL-CE/build-test.yml?style=for-the-badge)

[下载](https://github.com/RQ-Feng/PCL-CE/releases/latest) |
[上游 PCL CE](https://github.com/PCL-Community/PCL-CE) |
[上游 PCL 主线](https://github.com/Meloong-Git/PCL)

</div>

本仓库是 PCL CE 的非官方 Fork，主要改动是移除中国大陆地区的下载与安装限制，其余功能跟随上游更新。

- 自动同步上游 `dev`，但不会同步与地区限制相关的更改
- 版本号与上游保持对应
- 发布仅在本仓库的 GitHub Releases 进行

## 支持平台

### Windows

| 版本 | 架构 | 支持情况 | 环境要求 |
|---|---|---|---|
| Windows 11 24H2 (E) / 25H2 或以上 | x64、ARM64 | ✅ 完整支持 | [.NET 10 Runtime](https://get.dot.net/10) |
| Windows 10 21H2 / 22H2 | x64、ARM64 | ✅ 完整支持 | [.NET 10 Runtime](https://get.dot.net/10) |
| Windows Server 2022 (20348) 或以上 | x64、ARM64 | ✅ 完整支持 | [.NET 10 Runtime](https://get.dot.net/10) |
| Windows 10 1607 (E) / 1809 (E) | x64 | ⚠️ 有限支持 | [.NET 10 Runtime](https://get.dot.net/10) |
| 其他 Windows 11 / 10 / Windows Server、Windows 8.x、7 或更低版本 | / | ❌ 不支持 | / |

<small>`(E)` 指 Enterprise LTSC / ESU / Server 版本。</small>

<small>位于官方支持周期内的 Windows Insider Preview 版本通常一并受到完整支持，但部分功能有时可能无法正常工作。遇到问题可以尝试提交 Issue。</small>

### Linux

| 发行版 | 架构 | 支持情况 | 环境要求 |
|---|---|---|---|
| 常见 glibc 桌面发行版<br>（Ubuntu 22.04 及以上、Fedora 43 及以上、Arch Linux 等） | x64 | ✅ 支持 | [.NET 10 Runtime](https://get.dot.net/10)、X11、Wayland 实验 |
| 同上 | ARM64 | ✅ 支持 | [.NET 10 Runtime](https://get.dot.net/10)、X11 |
| 其他 glibc 桌面发行版 | x64、ARM64 | ⚠️ 有限支持 | 需要 glibc 2.27 及以上，并能使用 X11 桌面 |
| Alpine 等 musl 发行版 | x64、ARM64 | ❌ 不支持 | 当前产物尚未在 musl 环境验证 |

<small>默认使用 X11。设置 `PCL_USE_WAYLAND=1` 可以尝试原生 Wayland。如果初始化失败，会自动回退到 X11。使用 Wayland 还需要安装 `libwayland-client` 和 `libxkbcommon`。</small>

### macOS

| 版本 | 架构 | 支持情况 | 环境要求 |
|---|---|---|---|
| macOS 15 Sequoia 或以上 | Apple Silicon (ARM64)、Intel (x64) | ✅ 支持 | [.NET 10 Runtime](https://get.dot.net/10) |
| macOS 12 Monterey ~ 14 Sonoma | Apple Silicon (ARM64)、Intel (x64) | ⚠️ 有限支持 | [.NET 10 Runtime](https://get.dot.net/10) |
| macOS 11 Big Sur 或更低版本 | / | ❌ 不支持 | / |

<small>最新的 macOS Beta 版通常一并受到完整支持，但部分功能有时可能无法正常工作。遇到问题可以尝试提交 Issue。</small>

**✅ 完整支持**：会尽量提供支持，但请先确保使用最新版本。

**⚠️ 有限支持**：这些平台通常可以运行，但无法保证所有功能正常。遇到问题时建议先升级到完整支持的平台。

**❌ 不支持**：这些平台基本无法正常使用，甚至可能无法启动。请升级系统后再运行 PCL CE。

**注**：
- 仅对最新版本提供支持。
- 有些问题与系统环境有关。例如系统组件不完整时，仍需升级系统才能继续获得支持。
- 建议使用较新的操作系统，以获得更好的体验。
- 在不受支持的系统上仍可尝试运行，但可能遇到更多问题。

## 许可证

- `PCL.Launcher/` 和 `PCL.Launcher.Core/` 使用 [自定义许可证](PCL.Launcher.Core/LICENCE)
- 其余目录使用 [Apache License 2.0](LICENSE)
