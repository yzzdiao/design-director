# 设计总师 · Design Director

> **✨ 默认毛玻璃 · Liquid Glass 开箱即用**
>
> 2025 年苹果把导航和控件做成浮在内容上的玻璃层，接下来几年所有 APP/Web 都会抄它。
> 这个 Skill 把毛玻璃做成**默认材质**：彩色光晕衬底 + 浮动玻璃顶栏/搜索/底栏 + 高光边透光，
> 控件层拉满、内容层实色——不是全站玻璃卡的假高级，是苹果原版的层级打法。
> **装上它，你的 AI 做出来的界面自带 2026 流行感，不用你每次提醒。**
>
> 还自带 **AI 味检测器**：不用大模型、不用 API Key，纯代码扫出紫粉渐变、emoji 图标、占位废话、缺毛玻璃——上线前揪住 AI 味，error 不清零不许交付。

把 11 套设计体系（Mobbin、Dribbble、Behance ×2、Material Design 3、NN/g、Web 四层参考、Apple HIG、Fluent 2、Ant Design Mobile、Vant、Tailwind 令牌）+ 一套 Apple-First 四层操作系统，装进 AI 的一个 Skill。

装完以后，对它说一句 **「设计总师，做一个 XX 页面」**，它会按「定性卖/干 → 屏型 → 状态 → 毛玻璃控件层 → 平台规范 → AI 规则 → 验收闸门」走完一条完整流程，而不是给你一屏紫色渐变 + emoji + 三个等宽实心按钮。

## 同一个需求，无审美 vs 默认毛玻璃

需求完全一样：**做一个应用分身 APP 首页**。左边是裸 AI 的典型产出，右边是挂上「设计总师」之后。功能一模一样，脸完全不同。

![APP 首页对比](docs/glass/01-app-glass-vs-ugly.svg)

**做这个产品的官网**，同样如此。官网负责卖，控制台负责干活；毛玻璃只上控件层，不全站玻璃卡。

![官网对比](docs/glass/02-web-glass-vs-ugly.svg)

把差异拎出来说，是这些能指得出来的东西：

| 位置 | 无任何审美（裸 AI） | 设计总师 · 默认毛玻璃 |
| --- | --- | --- |
| 材质 | 紫粉渐变顶栏、重阴影卡片、黑底栏 | 彩色光晕衬底，顶栏/搜索/分段/底栏全是浮动毛玻璃，高光边透光 |
| 主操作 | 三个等权实心按钮，用户不知道点哪个 | 一屏一个主角、一个主 CTA，其余退后 |
| 图标 | emoji 凑数（💬🎵📕） | 实色图标 + 账号标注 + 角标，一眼知道是哪个号 |
| 色彩 | 紫、粉、青三个高饱和色抢戏 | 中性底 + 灰阶三级 + 只 1 个品牌色 |
| 文案 | 「欢迎来到官网！！」「暂无更多数据，快去添加吧~」 | 大标题说结果（「一个手机装下所有小号」），空状态给动作不给空白 |
| 层级 | 所有字一样粗、一样大 | 左对齐大标题、强排版、大留白，内容做主角界面退后 |

> 说明：左边是按「裸 AI 最常见的毛病」手工复刻的典型样张，不是某一具体产品的真实截图；右边为实际渲染。生成源文件在 `docs/glass/compare.html`，可以改成你自己的对比。更早的记账 App 三组对比（首页/表单/空状态）在 `docs/compare/`。

## 毛玻璃为什么是默认，而不是选项

- **流行是事实**：Liquid Glass 是 iOS 7 以来最大的一次视觉改版，安卓和 Web 正在跟。界面没有玻璃层，2026 年看起来就是旧。
- **白底上玻璃等于没做**：所以默认先给背景上色（彩色渐变光晕或图片内容衬底），再让控件浮上去透光。只加 `backdrop-filter` 不上衬底，是最常见的假毛玻璃。
- **只给控件层**：顶栏、搜索框、分段、底栏、Sheet、吸顶导航做玻璃；卡片、图标、表格保持实色。玻璃不叠玻璃，浮层越少越高级。
- **关掉要明示**：用户明确说不要、或与平台硬规范冲突（如桌面便签零阴影）时才关，并在交付说明里写明原因。克制实色是例外，不是默认。

打法全文在 [`references/15-apple-first-four-layer.md`](references/15-apple-first-four-layer.md) 第 1 层。

## 四层操作系统：先定性，再选层，不搞混

| 层 | 回答什么 | 来源 |
| --- | --- | --- |
| 第 1 层 苹果 HIG | 应该怎么做：层级、材质、字体、导航、动效 | Apple HIG / Liquid Glass / WWDC |
| 第 2 层 真实产品库 | 别人实际上怎么做：决策顺序，不学皮 | Mobbin / Refero / Page Flows |
| 第 3 层 网站审美库 | 好看能到什么程度：只管营销面 | Recent / SiteInspire / Land-book |
| 第 4 层 UX 原理 | 什么不许上场：否决权，评审裁判 | Laws of UX / NN/g / Baymard |

页面先定性：**卖东西（官网/落地页）→ 第 3 层结构 + 第 4 层转化校验；干活（APP/后台）→ 第 1 层规则 + 第 2 层顺序 + 第 4 层红线。**
同一产品三张脸：APP 脸、官网脸、控制台脸，同品牌色、同图标，参数完全不同。

## 它真实做出来的东西

**① 灵感便签 · Windows 桌面端**（Fluent 2：暖白纸底、1px 描边代替阴影、零 box-shadow、同心圆角、AI 助手不主动弹窗、每步可撤销）

![灵感便签 Windows](docs/shots/lingan-win.jpg)

**② 灵感便签 · Android App**（Material Design 3：单一源色生成整套角色色、弹簧动效、底部导航 + FAB、Bottom Sheet）

<img src="docs/shots/lingan-app-phone.jpg" width="380" alt="灵感便签 Android">

**③ 面试靶场 · gatsbyzz.site**（Web：简历工坊 → 简历杀毒 → 模拟面试 → 学习教程）

![面试靶场](docs/shots/site-home.jpg)

线上可玩：<https://gatsbyzz.site>　展示页：<https://gatsbyzz.site/design>

## 30 秒装上

```bash
git clone https://github.com/yzzdiao/design-director.git
```

把 `design-director` 整个目录复制到你的 AI Agent 的 user skills 目录（保持 `SKILL.md` 在目录根部），目录名建议用 `web-app-design-master`：

- 豆包工作区（Windows）：`C:\Users\<你>\AppData\Local\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills\web-app-design-master`
- 豆包工作区（macOS / 云主机）：`~/.doubao/agent_mode/workspace/.user_skills/web-app-design-master`
- 其他支持 `SKILL.md` 的 Agent：放进它约定的 skills 目录即可

然后新开一个对话，说：

- 「**设计总师**，做一个记账 App 的 Android 原型」
- 「用**设计总师**评审这个页面」
- 「用你学过的全部设计知识，给这个官网落地页定个审美」

## 里面有什么

| 文件 | 内容 |
| --- | --- |
| `SKILL.md` | 总入口：默认毛玻璃、五层设计权力表、13 条铁律、问题 → 手册路由、9 步工作流、验收闸门、审美基线、调用示例 |
| `references/16-slop-detector-and-commands.md` | **AI 味检测器 + 指令词**：13 条代码规则（`tools/slop-check.py`，退出码可挂 CI）、打分/精简/排版/配色/动效/大胆/收敛/毛玻璃/精修九个指令词 |
| `references/15-apple-first-four-layer.md` | **Apple-First 四层操作系统**：HIG 规则 / 真实产品顺序 / 网站审美上限 / UX 否决权、Liquid Glass 毛玻璃打法、应用路由表、同一产品三张脸 |
| `references/00-capability-map.md` | 总纲：11 套体系逐套「学到什么 / 优点 / 缺点 / 何时用 / 易错点」、冲突裁决优先级、20 条审美基线、六组交付闸门、翻车清单 |
| `references/01-mobbin-app-patterns.md` | 14 类 App 屏型（A–O）、八条总纲、标杆产品、14 条自检 |
| `references/03-dribbble-visual.md` | Shot 解剖、视觉硬规则、风格词典、Dribbble 化陷阱、12 条自检 |
| `references/04-behance-narrative.md` | 案例长页 10 段叙事、6 种设备摆法、标题标签规则、12 条自检 |
| `references/05-behance-mobile-aesthetic.md` | 手机 App 审美「编辑式克制」12 条宪章、行业微调 |
| `references/06-material3.md` | 动态取色与 26 个颜色角色、字阶、形状、动效、组件、12 条宪章、误用 |
| `references/07-nng-usability.md` | 10 条启发式、阈值数字、研究方法、界面指南、AI 产品规则 |
| `references/08-web-design.md` | Web 四层地图（流程 / 落地页 / 设计系统 / 合规）、Landing 解剖、选型纪律、18 条自检 |
| `references/09-apple-hig-ios.md` | iOS 八原则、Liquid Glass、Foundations、组件规则、12 条宪章 |
| `references/10-fluent2-windows.md` | Windows 双层令牌、三色板、材质、组件、AI Wait UX / Handoffs、12 条宪章 |
| `references/11-antd-mobile.md` · `12-vant.md` · `13-tailwind-tokens.md` | 三套移动端工程落地参考：默认 token、组件默认值、主题定制、preflight 冲突 |
| `references/14-platform-playbooks.md` | 落地手册：原型规格、原型 → 真应用（Android 壳 / Tauri 2）、桌面便签硬约束、无侵入自检、Logo 生成式做法 |

> `02` 号分册已于 2027-01-01 移除：原站 UI Garage 已停站，状态规则并入 `07` 与 `15`，编号留空不重排。

### 它被怎么用（工作流）

0. 定性：卖东西还是干活，平台是哪端（Android→M3 / iPhone→HIG / Windows→Fluent 2 / Web→四层）
1. 认屏型、写真实文案
2. 补状态六件套（首次空 / 无结果 / 骨架加载 / 错误可重试 / 成功确认 / 离线）
3. 定视觉方向：只抽 1 个色、1 个字族、1 个主视觉；**毛玻璃控件层默认开**
4. 落平台规范，颜色全走角色 / 令牌
5. 过可用性与 AI 规则（不主动弹窗、说依据、标草稿、带来源、可撤销、可关闭）
6. 交付高保真原型 / 真应用 / 作品集长页，无头自检 0 报错
7. 过六组验收闸门，删掉 20% 装饰

## 边界（先说清楚）

- 它是一个 **设计规范 + 裁决表 + 验收清单**，不是模型。界面最终长什么样，仍取决于执行它的模型和你的编码能力。
- 对比图里的「无审美」组是为演示复刻的典型样张，不是真实产品截图；毛玻璃组、灵感便签与面试靶场截图是实际渲染。
- 灵感便签里的 AI 摘要、语音识别为本地规则模拟，不是真实模型调用；面试靶场的 AI 深度版需要服务端配置。
- 覆盖平台以 Android / iOS / Windows / Web 为主，不包含小程序、车机、TV 等特殊形态。

## 许可

MIT。欢迎 fork、改名、改写、商用，保留出处即可。
