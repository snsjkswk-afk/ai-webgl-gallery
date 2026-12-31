# TALA FT-07 · 开卷录音机

[在线展示](https://snsjkswk-afk.github.io/ai-webgl-gallery/tala/) · [下载可编辑工程](https://raw.githubusercontent.com/snsjkswk-afk/ai-webgl-gallery/main/tala/out/TALA.blend) · [6 秒动画](out/TALA_motion.mp4) · [返回作品集](../README.md)

<img src="out/TALA.jpg" width="680" alt="TALA 录音机产品渲染，暖白机身配深绿面板、拉丝铝色卷盘和橙色录音键">

用 Blender 5.3.1 和 Python 构建的双盘录音机。左盘每 2 秒旋转一圈，右盘每 1.5 秒旋转一圈。两个卷盘在第 145 帧同时回到起始方向，因此只播放第 1 至 144 帧，避免循环接缝停顿。

## 在 Blender 里查看

1. 下载并打开 [TALA.blend](out/TALA.blend)。模型与材质都在文件内，查看工程无需执行脚本。
2. 鼠标移到 3D 视图，按 `Z` 选择「实体」，再按空格播放。需要检查盘面细节时暂停，按 `F12` 渲染当前帧。Cycles 在播放时会为每帧重新采样，实时画面可能发糊。
3. 想复现下方特写，可在大纲中选择 `02 | VU`，鼠标移回 3D 视图，按 `Ctrl + 小键盘 0` 切换活动相机。跳到第 49 帧，输出尺寸设为 1920 × 1080。

![仪表特写](out/TALA_detail.jpg)

## 设计与验证

- 两张静帧使用 Cycles。主灯移到机身左侧，使卷盘上的印字避开高光。表盘自发光强度从 1.25 调至 0.69，配合加宽的指针提高读数对比度。
- [无声运动预览](out/TALA_motion.mp4) 使用 Workbench 单独输出，采用环绕正交相机和深色背景。两根表针由关键帧驱动，卷径固定，转速用于演示差速运动。
- [检查记录](out/TALA_check.json) 包含场景统计、外部资源检查及多帧旋转角度。建模、灯光、动画脚本和渲染迭代由 Codex 辅助完成，工程经人工打开检查。

## 从脚本重建

在单独的工作副本中进入 `tala` 目录运行下列命令。需将 Blender 加入 PATH 或改用程序的完整路径。重建会重新生成同名工程，建议先备份个人修改。

```sh
# 快速试渲染，结果写入 check/
blender -b --factory-startup --python-exit-code 1 -P src/TALA.py

# 生成 out/TALA.blend 和两张 PNG。仅使用 CPU 时在 final 后追加 cpu
blender -b --factory-startup --python-exit-code 1 -P src/TALA.py -- final

# 复查关键帧和外部资源
blender -b --factory-startup --python-exit-code 1 -P src/verify.py

# 渲染 144 张动画帧，再用 FFmpeg 封装为视频
blender -b --factory-startup out/TALA.blend --python-exit-code 1 -P src/preview.py
ffmpeg -framerate 24 -start_number 1 -i frames/loop_%04d.png -c:v libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart preview.mp4
```

[core.py](src/core.py) 提供几何体、材质和摄影棚工具。[TALA.py](src/TALA.py) 构建机身、卷盘、带路与仪表。网页使用同分辨率 JPEG，重建脚本保留 PNG 原图。
