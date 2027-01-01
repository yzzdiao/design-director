<div align="center">

# ✨ 设计总师 · Design Director

### 默认毛玻璃。喊一个词改一个维度。改完机器验一遍。

**装上它，你的 AI 做界面自带 2026 流行感——不用你每次提醒「别用紫色渐变」「多留白」。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Liquid Glass](https://img.shields.io/badge/默认材质-Liquid_Glass-0a6cff)
![Slop Check](https://img.shields.io/badge/AI味检测器-13条规则-111111)
![Commands](https://img.shields.io/badge/指令词-9个-ff6a00)

</div>

---

## 先看脸：同一个需求，两种命

需求完全一样：**做一个应用分身 APP 首页**。左边是裸 AI，右边是挂上「设计总师」之后。功能一模一样，脸完全不同。

![APP 首页对比](docs/glass/01-app-glass-vs-ugly.svg)

官网也一样。导航毛玻璃，内容实色；大标题说结果，不说「欢迎来到官网」。

![官网对比](docs/glass/02-web-glass-vs-ugly.svg)

| 位置 | 裸 AI | 设计总师 |
| --- | --- | --- |
| 材质 | 紫粉渐变顶栏、重阴影、黑底栏 | 彩色光晕衬底 + 浮动毛玻璃栏，高光边透光 |
| 主操作 | 三个等权实心按钮，不知道点哪个 | 一屏一个主角、一个主 CTA |
| 图标 | emoji 凑数 💬🎵📕 | 实色图标 + 账号标注，一眼知道是哪个号 |
| 文案 | 「欢迎来到官网！！」「暂无数据」 | 「一个手机装下所有小号」，空状态给动作 |

> 左边是按「裸 AI 最常见的毛病」复刻的典型样张，右边为实际渲染。生成源文件在 `docs/glass/compare.html`，可以改成你自己的对比。

---

## 亮点一：默认毛玻璃 · Liquid Glass 开箱即用

2025 年苹果把导航和控件做成浮在内容上的玻璃层，这是 iOS 7 以来最大的一次视觉改版，接下来几年所有 APP/Web 都会抄它。**没有玻璃层的界面，2026 年看起来就是旧。**

这个 Skill 把毛玻璃做成**默认材质**，不是选项：

- **先给背景上色**——彩色渐变光晕或图片内容衬底，玻璃浮上去才透得出光。白底上加 `backdrop-filter` 等于没做，这是最常见的假毛玻璃。
- **只给控件层**——顶栏、搜索框、分段、底栏、Sheet、吸顶导航做玻璃；卡片、图标、表格保持实色。玻璃不叠玻璃，浮层越少越高级。全站玻璃卡是假高级。
- **关掉要明示**——你明确说不要、或与平台硬规范冲突时才关。克制实色是例外，不是默认。

```css
.glass {
  background: rgba(255,255,255,.44);
  backdrop-filter: blur(18px) saturate(1.7);
  border: 1px solid rgba(255,255,255,.78);
  box-shadow: inset 0 1px 0 rgba(255,255,255,.95),
              0 10px 28px rgba(70,60,120,.13);
}
```

打法全文：[`references/15-apple-first-four-layer.md`](references/15-apple-first-four-layer.md)

---

## 亮点二：AI 味检测器，上线前揪住它

铁律写得再好，模型也可能漏；**代码不会。**

```bash
$ python3 tools/slop-check.py page.html

✕ [S01] 紫粉渐变        .bar background:linear-gradient(#7b2ff7,#f107a3)
✕ [S02] 渐变字标题      background-clip:text
✕ [S04] 占位废话        「欢迎来到…」「暂无更多数据」「好评如潮」
! [S03] emoji 当图标     💬🎵📕🛒
! [S05] 重阴影卡片       box-shadow:0 8px 20px
! [G01] 缺毛玻璃控件层   有导航却没有 backdrop-filter

5 个 error，3 个 warn。error 不清零不许交付。
```

- **不用大模型、不用 API Key**，纯 Python 标准库，扫 HTML / CSS / JSX / TSX / Vue
- **13 条规则**条条对应设计铁律：紫粉渐变、渐变字、emoji 图标、占位废话、重阴影、Dialog 当表单、浅灰小字、首启弹权限……还有一条别家没有的 **G01 缺毛玻璃**
- **退出码可挂 CI**：`0` 过关，`1` 有 error。交付闸门最后一道是机器，不是自觉

规则表与误报处理：[`references/16-slop-detector-and-commands.md`](references/16-slop-detector-and-commands.md)

---

## 亮点三：九个指令词，一个词改一个维度

不用写长篇要求。喊一个词，只动那一处，其余锁死。

| 指令 | 别名 | 做什么 |
| --- | --- | --- |
| **打分** | critique | 给现有设计打分，指出最该改的 3 处，不直接改 |
| **精简** | distill | 删装饰、删废话、删等权按钮，留白加大 |
| **排版** | typeset | 字号阶梯、行高、对齐，层级拉开 |
| **配色** | colorize | 收敛到 1 个品牌色 + 灰阶三级 |
| **动效** | animate | 弹簧过渡、按压反馈，可打断 |
| **大胆** | bolder | 主视觉放大，标题更狠 |
| **收敛** | quieter | 降饱和、减阴影、减玻璃层数 |
| **毛玻璃** | glass | 控件层玻璃拉满，内容实色不动 |
| **精修** | polish | 上线前最后一轮：对齐、状态六件套、检测器清零 |

> 「设计总师，对这个页面**打分**」
> 「这个官网**毛玻璃** + **大胆**一点」
> 「上线前**精修**」

---

## 30 秒装上

```bash
git clone https://github.com/yzzdiao/design-director.git
```

把整个目录复制到你的 AI Agent 的 user skills 目录（保持 `SKILL.md` 在目录根部），目录名建议 `web-app-design-master`：

- 豆包工作区（Windows）：`C:\Users\<你>\AppData\Local\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills\web-app-design-master`
- 豆包工作区（macOS / 云主机）：`~/.doubao/agent_mode/workspace/.user_skills/web-app-design-master`
- 其他支持 `SKILL.md` 的 Agent：放进它约定的 skills 目录即可

然后新开一个对话，说一句：

- 「**设计总师**，做一个记账 App 的 Android 原型」
- 「用**设计总师**评审这个页面」
- 「做个官网落地页」——毛玻璃会自动开，不用提醒

---

## 它背后是什么

不是一句提示词，是一整套沉淀：

- **Apple-First 四层操作系统**：HIG 规则 / 真实产品决策顺序 / 网站审美上限 / UX 否决权，先定性这页是卖东西还是干活，再决定由哪一层说了算，不搞混（`references/15`）
- **11 套设计体系分册**：Mobbin 屏型、Dribbble 视觉、Behance 叙事与编辑式克制、Material Design 3、NN/g 可用性、Web 四层、Apple HIG、Fluent 2、Ant Design Mobile、Vant、Tailwind 令牌（`references/00`–`14`，02 已移除：原站停站）
- **13 条铁律 + 验收闸门**：一屏一个主角、状态六件套、默认毛玻璃、检测器清零才交付（`SKILL.md`）

同一产品三张脸：APP 脸、官网脸、控制台脸，同品牌色、同图标，参数完全不同。

## 边界（先说清楚）

- 它是**设计规范 + 裁决表 + 检测器**，不是模型。界面最终长什么样，仍取决于执行它的模型。
- 对比图里的「无审美」组是为演示复刻的典型样张，不是真实产品截图；毛玻璃组为实际渲染。
- 检测器是启发式规则，命中先看上下文；确属误报在交付说明里注明。

## 许可

MIT。欢迎 fork、改名、改写、商用，保留出处即可。

<div align="center">

**默认毛玻璃 · 喊词改版 · 机器验货**

如果它让你的 AI 少产出一张紫粉渐变页面，点个 Star ⭐

</div>
