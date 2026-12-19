[简体中文](README.md) | **English** | [繁體中文](README-ZH_TW.md)

> [!IMPORTANT]
> This repository is an unofficial fork of [PCL Community Edition (PCL CE)](https://github.com/PCL-Community/PCL-CE) with the mainland China download and installation restriction removed.
> It follows upstream releases and is published only on this repository's GitHub Releases.

<div align="center">

<img src="PCL.Launcher/Assets/Images/icon.svg" alt="Logo" width="80" height="80">

# PCL CE CN

![GitHub Release](https://img.shields.io/github/v/release/RQ-Feng/PCL-CE?label=release&logo=github&style=for-the-badge)
![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/RQ-Feng/PCL-CE/build-test.yml?style=for-the-badge)

[Download](https://github.com/RQ-Feng/PCL-CE/releases/latest) |
[Upstream PCL CE](https://github.com/PCL-Community/PCL-CE) |
[Upstream PCL](https://github.com/Meloong-Git/PCL)

</div>

This is an unofficial fork of PCL CE. The main change is the removal of the mainland China download and installation restriction; other features follow upstream.

- Automatically syncs upstream `dev`, excluding changes related to the region restriction
- Uses the same version numbers as upstream
- Releases are published only on this repository's GitHub Releases

## Supported Platforms

### Windows

| Version | Architecture | Support | Requirements |
|---|---|---|---|
| Windows 11 24H2 (E) / 25H2 or later | x64、ARM64 | ✅ Fully supported | [.NET 10 Runtime](https://get.dot.net/10) |
| Windows 10 21H2 / 22H2 | x64、ARM64 | ✅ Fully supported | [.NET 10 Runtime](https://get.dot.net/10) |
| Windows Server 2022 (20348) or later | x64、ARM64 | ✅ Fully supported | [.NET 10 Runtime](https://get.dot.net/10) |
| Windows 10 1607 (E) / 1809 (E) | x64 | ⚠️ Limited Support | [.NET 10 Runtime](https://get.dot.net/10) |
| Other Windows 11 / 10 / Windows Server、Windows 8.x、7 or earlier | / | ❌ Not supported | / |

<small>`(E)` means Enterprise LTSC / ESU / Server editions.</small>

<small>Windows Insider Preview versions with official support are usually fully supported as well, but sometimes a few features may not work properly. Please try to submit an Issue if you encounter any problems.</small>

### Linux

| Distribution | Architecture | Support | Requirements |
|---|---|---|---|
| Common glibc desktop distributions<br>(Ubuntu 22.04 or later, Fedora 43 or later, Arch Linux, etc.) | x64 | ✅ Supported | [.NET 10 Runtime](https://get.dot.net/10), X11, Wayland experimental |
| Same as above | ARM64 | ✅ Supported | [.NET 10 Runtime](https://get.dot.net/10), X11 |
| Other glibc desktop distributions | x64, ARM64 | ⚠️ Limited Support | Requires glibc 2.27 or later and a working X11 desktop |
| Alpine and other musl distributions | x64, ARM64 | ❌ Not supported | Current artifacts have not been tested on musl |

<small>X11 is used by default. Set `PCL_USE_WAYLAND=1` to try native Wayland. If initialization fails, it falls back to X11 automatically. Wayland also requires `libwayland-client` and `libxkbcommon`.</small>

### macOS

| Version | Architecture | Support | Requirements |
|---|---|---|---|
| macOS 15 Sequoia or later | Apple Silicon (ARM64), Intel (x64) | ✅ Supported | [.NET 10 Runtime](https://get.dot.net/10) |
| macOS 12 Monterey ~ 14 Sonoma | Apple Silicon (ARM64), Intel (x64) | ⚠️ Limited support | [.NET 10 Runtime](https://get.dot.net/10) |
| macOS 11 Big Sur or earlier | / | ❌ Not supported | / |

<small>The latest macOS Beta version is usually fully supported as well, but sometimes a few features may not work properly. Please try to submit an Issue if you encounter any problems.</small>

**✅ Fully supported**: We will provide as much support as possible. Please make sure you are using the latest version.

**⚠️ Limited support**: These platforms usually work, but we cannot guarantee that every feature will work correctly. Please upgrade to a fully supported platform before reporting an issue.

**❌ Not supported**: These platforms generally cannot run PCL CE, and may not even start. Please upgrade your system before using PCL CE.

**Note**:
- Only the latest version is supported.
- Some issues depend on the system environment. For example, if system components are incomplete, you may still need to upgrade your system to get further support.
- We recommend a newer OS for a better experience.
- You can still try running PCL CE on unsupported systems, but you may run into more problems.

## License

- `PCL.Launcher/` and `PCL.Launcher.Core/` use [Custom License](PCL.Launcher.Core/LICENCE)
- All other directories use [Apache License 2.0](LICENSE)
