# JetBrains-Sarasa-Mono

由 [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) 和
[等距更纱黑体 SC](https://github.com/be5invis/Sarasa-Gothic) 混合，并加入
[Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) 图标的字体，适用于终端和代码编辑器。

## 下载与安装

从 [Releases](https://github.com/wkingnet/JetBrains-Sarasa-Mono/releases) 下载
`JetBrains-Sarasa-Mono-Nerd.ttf` 并安装。字体内部名称为
**JetBrains-Sarasa-Mono-Nerd**；安装后在终端或编辑器中选择此字体，并重启应用。
Linux 安装后可运行 `fc-cache -f` 刷新字体缓存。

## Nerd Fonts 图标

构建使用 Nerd Fonts `v3.5.1`，包含 Braille、Codicons、Font Awesome、
Font Awesome Extension、Font Logos、Octicons、Pomicons、Powerline、
Powerline Extra、Power Symbols 和 Weather 图标。

未包含 Material Design Icons：Sarasa Mono SC 的 CJK 字形与完整 Nerd Fonts 图标集合并后会超过
TTF 格式 65,535 个字形的上限。当前图标集在保留常用 Nerd Fonts 图标的同时避免超过此限制。

## 自行构建

GitHub Actions 会在推送符合 `v*.*.*` 格式的 tag 时构建并发布字体，也可以在 Actions 页面手动运行
`Generate Patched Fonts`。工作流下载最新 Sarasa Mono SC，使用固定版本的 Nerd Fonts 图标与补丁器生成字体，并将字体内部名称设为 **JetBrains-Sarasa-Mono-Nerd**。
