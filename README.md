# AI 实时三维作品集 · WebGL Gallery

四个**单文件 HTML** 实时三维场景，全部为纯前端实现：不用构建、不用装依赖，下载后双击就能打开。

- **渲染方式**：WebGL2 自研管线 / three.js / WebGPU + WGSL —— 四种不同的技术路线
- **交互方式**：键鼠 + 触屏，均支持移动端
- **部署方式**：静态托管即可（GitHub Pages / 任意静态服务器）

> 打开 [`gallery.html`](gallery.html) 可以在卡片式导航页里挑作品。

---

## 作品一览

| # | 作品 | 技术栈 | 体积 | 直接打开 |
|---|------|--------|------|----------|
| 01 | **余烬环线 · 潮汐夜赛**<br>Ember Ring · Tidal Night Run | WebGL2 + GLSL ES 3.00，自研渲染管线 | 181 KB | [`index.html`](index.html) |
| 02 | **星湖 · 3D 动漫世界**<br>Star Lake · Anime World | three.js（内联打包，单文件离线可跑） | 691 KB | [`anime-world.html`](anime-world.html) |
| 03 | **澄湾水岸 · 景观三维演示**<br>Clearwater Shore · Landscape Study | three.js r128（CDN 加载） | 83 KB | [`clearwater-landscape.html`](clearwater-landscape.html) |
| 04 | **环礁果冻 · 材质研究**<br>Atoll Jelly · Material Studies | WebGPU + WGSL | 74 KB | [`环礁果冻-Atoll-Jelly.html`](环礁果冻-Atoll-Jelly.html) |

---

## 01 · 余烬环线 · 潮汐夜赛

![余烬环线](screenshots/ember-ring.png)

雨夜湾岸赛道的实时驾驶场景：尾灯拖光、湿路面反射、霓虹拱门隧道与潮汐闸门计时赛段。
**不依赖任何三维库**，从着色器、矩阵变换到后处理全部自己写。

**操作**

| 按键 | 功能 |
|------|------|
| `←` `→` | 转向 |
| `↑` `↓` | 油门 / 制动 |
| `C` | 切换镜头（追尾 / 巡航等） |
| `W` | 雨刷 |
| `空格` | 暂停 / 继续 |

界面里还有「接管驾驶 / 自动巡航」开关和**图形设置面板**：画质档位（低 / 中 / 高 / 超高 / 自定义）、渲染长边（最高 3840 像素）、帧率上限、显卡偏好，以及档位对照说明。

---

## 02 · 星湖 · 3D 动漫世界

![星湖动漫世界](screenshots/anime-world.png)

银河、极光、雪山剪影与湖面倒影构成的动漫风格夜景。木栈桥与岸边灯球是唯一暖光源，氛围全靠光照与雾效调出来。

**操作**

| 按键 / 按钮 | 功能 |
|------|------|
| `W` `A` `S` `D` / 方向键 | 移动，拖动鼠标旋转视角，点击湖面或草地移动 |
| `空格` | 跳 |
| `L` | 极光 |
| `B` | 召唤流星 |
| `C` | 划船 |
| `H` | 隐藏界面 |
| `P` | 拍照（导出当前画面） |

底部按钮另有「流星 / 极光 / 放飞萤火 / 划船 / 自动巡游 / 拍照 / 隐藏界面」。
three.js 已内联进 HTML 文件，**断网也能打开**。

---

## 03 · 澄湾水岸 · 景观三维演示

![澄湾水岸](screenshots/clearwater-landscape.png)

一个居住庭院 + 滨水公园的景观方案演示：四栋住宅、河道、泳池、儿童场地、树阵与步道按实际尺度搭建，配色偏建筑图纸风格。

**交互**

- 拖动旋转视角、滚轮缩放、右键拖动平移（触屏：单指旋转、双指缩放平移）
- 三种视角一键切换：**鸟瞰 / 人视 / 俯视**
- 点击编号圆点（1–6）查看节点说明，点击水面产生涟漪

> 依赖 `https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js`，**首次打开需要联网**；CDN 不可达时会给出明确提示与重试按钮。

---

## 04 · 环礁果冻 · 材质研究

<table>
<tr>
<td width="50%"><img src="screenshots/atoll-jelly-1.jpg" alt="环礁果冻：水上飞机滑行出港"></td>
<td width="50%"><img src="screenshots/atoll-jelly-2.jpg" alt="环礁果冻：水上飞机停靠栈桥"></td>
</tr>
<tr>
<td align="center"><sub>水上飞机滑行出港 · TAXIING OUT</sub></td>
<td align="center"><sub>水上飞机停靠栈桥 · DOCKED AT THE JETTY</sub></td>
</tr>
</table>

用 **WebGPU + WGSL** 实时光线追踪风格渲染的一块明胶：次表面散射让光在胶体内部扩散，折射让背后的环礁变形，拖动时果冻会跟随晃动。

- 拖动旋转、滚轮缩放、轻点果冻触发形变
- 附带「水上飞机时刻」小场景：停靠栈桥 → 滑行出港 → 起飞倒计时
- 无 WebGPU 的浏览器会显示一段优雅降级说明（不会白屏）

> **需要支持 WebGPU 的浏览器**：新版 Chrome / Edge / Safari，并开启硬件加速。上方两张为实际运行画面。

---

## 本地运行

方式一：直接双击 HTML 文件。

方式二（推荐，行为更接近线上）：

```bash
# 任选其一
python -m http.server 8000
npx serve .
```

然后打开 <http://localhost:8000/gallery.html>。

---

## 文件结构

```
.
├── gallery.html                  # 作品导航首页
├── index.html                    # 01 余烬环线 · 潮汐夜赛
├── anime-world.html              # 02 星湖 · 3D 动漫世界
├── clearwater-landscape.html     # 03 澄湾水岸 · 景观三维演示
├── 环礁果冻-Atoll-Jelly.html      # 04 环礁果冻 · 材质研究（需 WebGPU）
├── screenshots/                  # README 预览图
├── README.md
└── LICENSE
```

## 在线预览

已开启 **GitHub Pages**，直接访问（建议 Chrome / Edge）：

- 作品导航页：https://snsjkswk-afk.github.io/ai-webgl-gallery/gallery.html
- 01 余烬环线：https://snsjkswk-afk.github.io/ai-webgl-gallery/index.html
- 02 星湖动漫世界：https://snsjkswk-afk.github.io/ai-webgl-gallery/anime-world.html
- 03 澄湾水岸：https://snsjkswk-afk.github.io/ai-webgl-gallery/clearwater-landscape.html
- 04 环礁果冻：https://snsjkswk-afk.github.io/ai-webgl-gallery/%E7%8E%AF%E7%A4%81%E6%9E%9C%E5%86%BB-Atoll-Jelly.html

## 说明

- 所有作品为个人实验/演示性质，代码即页面，欢迎阅读、参考实现思路。
- 01–03 的预览图由无头 Chrome 的 SwiftShader 软件渲染生成，真实显卡下画质与帧率更好；04 的两张为实机运行截图。
- 除「澄湾水岸」外均无外部依赖，可离线运行。

## License

MIT
