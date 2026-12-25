# 蝰蛇音效精简驱动

**Xperia 1 III · Android 13**　0.1.0　|　MroSung

给 Xperia 音频设定提供精简的蝰蛇处理，配合系统增强显示每次播放的实际状态。

适配机型：XQ-BC72 国行，固件 61.2.G.0.72A。组件：`ViPER4Android-RE`。

**[下载本地组装包](https://github.com/Mrosunn/Xperia-ViPER-Lite/releases/download/v0.1.0/Xperia-ViPER-Lite-0.1.0-kit.zip)** · [所需文件及版本校验](https://github.com/Mrosunn/Xperia-ViPER-Lite/blob/v0.1.0/tools/REQUIRED.json)

此附件不能直接安装。下载同一发行页的 `assemble.py`，将自己持有的匹配文件放入 `deps` 目录，使用 Python 3 执行：

```text
python assemble.py Xperia-ViPER-Lite-0.1.0-kit.zip deps output
```

组装只在电脑上进行，所有依赖及成品都要通过 SHA-256 校验，成功后安装 `output/Xperia-ViPER-Lite-0.1.0.zip`。

## 功能

- 保留输出增益与限制、响度均衡、脉冲卷积、立体声及扬声器优化。参数在索尼音频设定中调整，没有额外的桌面入口。
- 播放时展开「声音和显示屏状态」：「工作中」表示当前正在处理，进入音频设定可以查看具体启用的项目；「已让出」表示本次播放优先保留直出。

## 使用

1. 先安装配套音频服务与系统增强。若设备已有同名驱动，先保存原配置；同一时间只保留一份驱动。
2. 在兼容的模块管理器中选择精简版 ZIP，重启后进入「音频设定 → 蝰蛇音效」。首次使用先把音量调低，再打开总开关。
3. 切换到扬声器或有线设备播放并查看状态。回退时先关总开关，停用本模块并重启。

配套项目：[音频设定扩展](https://github.com/Mrosunn/Xperia-Audio) · [系统增强](https://github.com/Mrosunn/Xperia-System-Enhancements)

基于 ViPERFX_RE v2.1.2 和 ViPERDSP 的个人精简版。保留上游声明，驱动二进制仅用于个人恢复。

## 实机画面

**下拉音乐卡片：蝰蛇音效工作中**

<a href="docs/images/viper-live.png"><img src="docs/images/viper-live.png" alt="下拉音乐卡片：蝰蛇音效工作中" width="430"></a>

**音频设定：四项处理正在生效**

<a href="docs/images/effects-live.png"><img src="docs/images/effects-live.png" alt="音频设定：四项处理正在生效" width="430"></a>

**对照：原采样优先时让出**

<a href="docs/images/panel-expanded.png"><img src="docs/images/panel-expanded.png" alt="对照：原采样优先时让出" width="430"></a>

**立体声调节**

<a href="docs/images/stereo-ui.png"><img src="docs/images/stereo-ui.png" alt="立体声调节" width="430"></a>
