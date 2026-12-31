# MA 潮汐廊 · Interval

[在线展示](https://snsjkswk-afk.github.io/ai-webgl-gallery/ma/) · [下载 MA.blend](https://raw.githubusercontent.com/snsjkswk-afk/ai-webgl-gallery/main/ma/out/MA.blend) · [返回作品集](../README.md)

![中轴视角](out/MA.jpg)

一座临水的概念建筑。中轴机位把漆球放在圆洞中心线下方，两边的走廊把视线引向远山。侧机位则让日轮与漆球分开，露出水面上两种不同的反光。

## 在 Blender 中切换视角

用 Blender 5.3.1 打开 [MA.blend](out/MA.blend)。工程是静帧场景，可直接查看和编辑，无需运行脚本。在大纲视图中选择相机，将鼠标移到 3D 视图，按 `Ctrl + 小键盘 0` 将所选相机设为活动相机，按 `F12` 渲染。

| 相机 | 焦距 | 成片尺寸 | 观察重点 |
|---|---|---|---|
| 01 · Axial | 32 mm | 2048 × 1152 | 中轴、洞口、柱廊与投影 |
| 02 · From the steps | 49 mm | 1920 × 1080 | 漆面高光、远山与水纹 |

![台阶侧视角](out/MA_detail.jpg)

## 设计与调优

- 踏步下方的支撑宽度由 0.251 增至 0.312，并向外对齐，减少侧面显眼的黑缝。
- 把顶灯改成圆形，漆球粗糙度从 0.244 提到 0.305，柔化灯具在曲面上的反光。
- 水面用噪波和凹凸节点模拟细小波纹。远山由多层轮廓构成，针对这两个机位布局。

## 从脚本重建

在 `ma` 目录的独立副本里运行。使用 Blender 自带的 Python 环境，若系统找不到 `blender`，请改用程序完整路径。生成定稿会写入 `out` 下的同名工程，请先备份个人修改。

```sh
# 低采样试渲染，结果写入 check/
blender -b --factory-startup --python-exit-code 1 -P src/MA.py

# 输出正式工程及两张 PNG 图像。若需 CPU 渲染，在 final 之后加 cpu
blender -b --factory-startup --python-exit-code 1 -P src/MA.py -- final

# 检查外部资源、场景分辨率、相机焦距与主要物体的位置
blender -b --factory-startup --python-exit-code 1 -P src/verify.py
```

[场景脚本](src/MA.py) · [建模与渲染工具](src/core.py) · [检查记录](out/MA_check.json)

使用 Codex 辅助编写 Blender Python 脚本并迭代渲染。网页展示图采用与原渲染同分辨率的 JPEG。
