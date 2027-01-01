# 设计总师 · Design Director

> **✨ 默认毛玻璃 · Liquid Glass 开箱即用**
> 2025 年苹果把导航和控件做成浮在内容上的玻璃层，接下来几年所有 APP/Web 都会抄它。这个 Skill 把毛玻璃做成**默认材质**：彩色光晕衬底 + 浮动玻璃顶栏/搜索/底栏 + 高光边透光，控件层拉满、内容层实色——不是全站玻璃卡的假高级，是苹果原版的层级打法。装上它，你的 AI 做出来的界面自带 2026 流行感。


把 12 套设计体系（Mobbin、UI Garage、Dribbble、Behance ×2、Material Design 3、NN/g、Web 四层参考、Apple HIG、Fluent 2、Ant Design Mobile、Vant、Tailwind 令牌）装进 AI 的一个 Skill。2027-01-01 新增第 15 册「Apple-First 四层操作系统」：先定性这页是卖东西还是干活，再决定由哪一层说了算，附 Liquid Glass 毛玻璃的流行打法与官网/控制台两张脸。

装完以后，对它说一句 **「设计总师，做一个 XX 页面」**，它会按「定性卖/干 → 屏型 → 状态 → 毛玻璃控件层 → 平台规范 → AI 规则 → 验收闸门」走完一条完整流程，而不是给你一屏紫色渐变 + emoji + 三个等宽实心按钮。

![同一个 AI，为什么做出来的界面像 2010 年的？](docs/compare/00-cover.png)

## 同一个需求，前后对比

需求完全一样：**做一个记账 App**。A 组是把需求直接丢给 AI，B 组是挂上「设计总师」之后。三组对比分别是首页、表单、空状态。

![首页对比](docs/compare/01-home.png)

![表单对比](docs/compare/02-form.png)

![空状态对比](docs/compare/03-empty.png)

把差异拎出来说，是这些能指得出来的东西：

| 位置 | 裸 AI 的典型做法 | 挂上设计总师之后 |
| --- | --- | --- |
| 色彩 | 满屏紫蓝渐变，3 个高饱和按钮抢戏，强调色约 42% | 纸底 + 一个陶土色，只给进度条和唯一主按钮（约 6%） |
| 主操作 | 三个并列实心按钮，用户不知道点哪个 | 一屏只有一个「记一笔」，88px 触控区 |
| 层级 | 所有字都 800 粗体，图标全是 emoji | 衬线大标题 44px / 金额 62px / 辅助 22px 灰，三级分明 |
| 阴影 | 9 处投影 + 玻璃卡片堆叠 | 0 投影，底色分层 + 1px 描边，圆角统一 28 |
| 表单校验 | 刚打开就满屏红字，报错挂在顶部 | 失焦 / 提交才校验，错误挂在字段下说清怎么改 |
| 表单结构 | 5 个带框输入框平铺，重要和不重要长一样 | 金额做主视觉 84px，分类用 chip，备注用下划线，只留必要项 |
| 按钮 | 「提交」「重置」两个等权实心按钮 | 只有一个「保存这一笔」，取消收进右上角 |
| 空状态 | 转圈 + 「暂无数据」+ 「快去添加吧~」 | 一句人话 + 一句预期收益 + 两个出口 + 一个示例提示 |

> 说明：A 组界面是按「裸 AI 最常见的毛病」手工复刻的典型样张，不是某一具体产品的真实截图；B 组为实际渲染。生成脚本与源文件在 `docs/compare/`（`compare.html` + `render_compare.py`），可以改成你自己的对比。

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
| `SKILL.md` | 总入口：五层设计权力表、12 条铁律、问题 → 手册路由、9 步工作流、验收闸门、审美基线、调用示例 |
| `references/00-capability-map.md` | 总纲：12 套体系逐套「学到什么 / 优点 / 缺点 / 何时用 / 易错点」、冲突裁决优先级、20 条审美基线、六组交付闸门、翻车清单 |
| `references/01-mobbin-app-patterns.md` | 14 类 App 屏型（A–O）、八条总纲、标杆产品、14 条自检 |
| `references/02-ui-garage-patterns.md` | 20 张 UI pattern 完成度卡（空态、错误态、确认、撤销、OTP、权限、付费…）、三端差异、20 条自检 |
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
| `references/15-apple-first-four-layer.md` | Apple-First 四层操作系统：HIG 规则 / 真实产品顺序 / 网站审美上限 / UX 否决权、Liquid Glass 毛玻璃打法、应用路由表、同一产品三张脸（APP/官网/控制台） |

### 它被怎么用（工作流）

0. 定性平台（Android→M3 / iPhone→HIG / Windows→Fluent 2 / Web→四层）
1. 认屏型、写真实文案
2. 补状态六件套（首次空 / 无结果 / 骨架加载 / 错误可重试 / 成功确认 / 离线）
3. 定视觉方向：只抽 1 个色、1 个字族、1 个主视觉
4. 落平台规范，颜色全走角色 / 令牌
5. 过可用性与 AI 规则（不主动弹窗、说依据、标草稿、带来源、可撤销、可关闭）
6. 交付高保真原型 / 真应用 / 作品集长页，无头自检 0 报错
7. 过六组验收闸门，删掉 20% 装饰

## 边界（先说清楚）

- 它是一个 **设计规范 + 裁决表 + 验收清单**，不是模型。界面最终长什么样，仍取决于执行它的模型和你的编码能力。
- 对比图里的 A 组是为演示复刻的典型样张，不是真实产品截图；B 组、灵感便签与面试靶场截图是实际渲染。
- 灵感便签里的 AI 摘要、语音识别为本地规则模拟，不是真实模型调用；面试靶场的 AI 深度版需要服务端配置。
- 覆盖平台以 Android / iOS / Windows / Web 为主，不包含小程序、车机、TV 等特殊形态。

## 许可

MIT。欢迎 fork、改名、改写、商用，保留出处即可。