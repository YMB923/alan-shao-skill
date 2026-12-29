# 来源清单 · Sources（访问日期：2026-12-29；抖音/小红书等样本沿用 2026-12-26，Asia/Shanghai）

> 证据等级：A=平台/本人公开页面或公开接口快照；B=第三方整理/榜单/媒体；C=推断。链接可能失效或变动，引用前请重新打开。本包不包含平台 cookie、token、或私密信息。等级与口径的总审计见 [平台审计](research/06-platform-audit-2026-12.md)。

## 1. 原始底稿、方法参考与致谢

| 等级 | 来源 | 用途/说明 |
|---|---|---|
| A/B | [big-wolf-1/shao-ailun-perspective](https://github.com/big-wolf-1/shao-ailun-perspective) | 用户提供的起步底稿；只作线索并署名。本仓库的 SKILL、案例卡与 README 已重写；仓库未检测到 LICENSE。 |
| B | [maxiaochaos/alan-shao-skill](https://github.com/maxiaochaos/alan-shao-skill)（MIT） | 第三方整理：部分 X 早期样本、抖音 32 条、121 条口号、小红书 51 条归档与表达观察；本包使用其部分数据/线索并保留署名与 MIT 通知。 |
| B | [张雪峰.skill](https://github.com/alchaincyf/zhangxuefeng-skill)（MIT） | 仅参考其 README/SKILL 的包装与章节呈现形式（标题、徽章、效果示例、简介、结构导航）；不采用其人格、口音、原话与案例。 |
| B | [女娲.skill](https://github.com/alchaincyf/nuwa-skill)（MIT） | 五层蒸馏结构、案例卡与质检规则的思路来源；不把其任何人物内容当邵艾伦事实。 |

## 2. X / Twitter（@AlanShao111）

- 主页：[x.com/AlanShao111](https://x.com/AlanShao111)
- FxTwitter 单帖 author 资料（2026-12-29 深夜）：**234,890 followers**、following 178、likes 1,917、media 307、**statuses 3,453**（比本快照 3,253 条高约 200，差额未逐条对账；12-26 旧资料为 230,851 followers、3,382 statuses、303 media，口径不同不混用）
- 逐帖游标：`https://api.fxtwitter.com/2/profile/AlanShao111/statuses?count=30&with_replies=true`（用返回的 `cursor.bottom` 翻页；初始全量于 2026-12-26 抓取）。2026-12-29 通过 [Nitter 公开个人页](https://nitter.net/AlanShao111) 翻页发现 12-26 后新增的 41 条帖子 ID，再逐条请求 FxTwitter 单帖接口核对正文/互动并合并。当天晚间再以 Nitter 公开时间线（实测 `nitter.cf/AlanShao111` 原帖流与 `/with_replies` 回复流）翻到较早页面作为 ID 线索，逐条回源 FxTwitter 单帖接口取正文与互动，补回 **47 条**（37 回复、9 引用、3 带媒体；其中只有 10 条早于 2026-07-26）。深夜第三轮再以 Nitter 全时间线（`/AlanShao111` 原帖流 86 页 + `/with_replies` 回复流 367 页）翻到底作 ID 线索，逐条回源 FxTwitter 单帖接口，补回 **51 条**（3 回复、18 引用、14 带媒体；50 条早于 2026-07-26，最早 2025-08-23）。当前去重原始记录 **4,657 条**，按 `author.screen_name == AlanShao111` 过滤得 **3,253 条本人推文**（最早 2025-08-23，主力 2026-07-26～2026-12-29 共 3,193 条，Asia/Shanghai；含回复 1,578、引用 157、带媒体 294），另 1,404 条他人回复剔除。规范化见 [`x_posts_2025-08-23_12-29.json`](data/x_posts_2025-08-23_12-29.json)。
- 补档限制：深夜 Nitter 原帖流翻完 86 页、回复流翻到 367 页后持续 429；Cloudflare Turnstile 未通过、未绕开，停止硬闯。匿名 FxTwitter 游标只到 2026-07-25。因此最早只补回 2025-08-23 的零星帖（早于 07-26 共 60 条），**2025-08-23 之前为空，2025-08-23～2026-07-25 不完整**，不能称全量历史。
- 自报 14 天流量收益（自述 X 部分 8,715.92）：[X 2026-10-04 原帖](https://x.com/AlanShao111/status/2106526799085916533)
- 孙宇晨[对谈主推（46,751 赞）](https://x.com/AlanShao111/status/2108406850727076182)（2026-10-09）
- [对谈预告（7,085 赞）](https://x.com/AlanShao111/status/2108103781103886379)（2026-10-08）
- [对谈完整版推文（5,988 赞）](https://x.com/AlanShao111/status/2108407966236020814)（2026-10-09）
- [「我先练为敬」（3,489 赞）](https://x.com/AlanShao111/status/2089049662611399110)（2026-08-17，UTC+8）
- [薄肌 dating 自由帖（2,454 赞）](https://x.com/AlanShao111/status/2089045276598436169)（2026-08-17，UTC+8）
- [版本答案「孙宇晨（薄肌版）」（1,864 赞）](https://x.com/AlanShao111/status/2092995503688720847)（2026-08-27）；[引用帖 3,638 赞](https://x.com/AlanShao111/status/2093006080318279724)
- [「早点睡 > … / 睡眠高于一切！！！！」](https://x.com/AlanShao111/status/2104554466796044447)（2026-09-28）
- [反高光比较 / 8 年无人看长帖](https://x.com/AlanShao111/status/2110221558589411356)（2026-10-14）
- [AI 焦虑买 MacBook](https://x.com/AlanShao111/status/2109166677313405416)（2026-10-11）
- [Small ego](https://x.com/AlanShao111/status/2110476511639949412)（2026-10-15）
- [口语教学杠杆](https://x.com/AlanShao111/status/2111973356291625166)（2026-10-19）
- [研究是最高级的拖延](https://x.com/AlanShao111/status/2117240810856943892)（2026-11-02）
- [别高估意志力](https://x.com/AlanShao111/status/2121930713088008207)（2026-11-15）
- [「我被套成傻逼了」](https://x.com/AlanShao111/status/2129032196233232712)（2026-12-05）
- [英语方法对比](https://x.com/AlanShao111/status/2130080052889198993)（2026-12-08）
- [「带 31 岁认知回 20 岁」](https://x.com/AlanShao111/status/2135996647234773334)（2026-12-24）
- [邀请立党公开 PK](https://x.com/AlanShao111/status/2096461805581467855)（2026-09-06）
- 2026-12-26 后新增代表帖：[《2027 年国内年轻人最爽的生活方式》](https://x.com/AlanShao111/status/2137070724552806867)、[《20 多岁男生迷茫的三个原因》](https://x.com/AlanShao111/status/2136778809680838798)、[《AGI 虚无主义》](https://x.com/AlanShao111/status/2137124327606694082)、[《中登起大飞》](https://x.com/AlanShao111/status/2137024236288106684)、[《剪辑要被 AI 干没了》](https://x.com/AlanShao111/status/2137432157513793923)、[《杠杆再大也得先有能放大的东西》](https://x.com/AlanShao111/status/2137748534858502169)
- 工具/平台观察：[《公众号没人看了…2027 新人自媒体从哪开始》](https://x.com/AlanShao111/status/2137395633959145717)、[《发 X 很多时候一句话就是整条帖子》](https://x.com/AlanShao111/status/2137888613715362096)
- 晚间补档代表帖：[09-21 找人 Pitch，向上社交的本质](https://x.com/AlanShao111/status/2101916374641873177)、[10-01 上桌玩家行为](https://x.com/AlanShao111/status/2105560675972165719)、[07-14 年轻人版本答案](https://x.com/AlanShao111/status/2076911079226311107)、[02-27 AI 压缩成本不压缩人性](https://x.com/AlanShao111/status/2027268909511172441)、[06-05 英文信息差](https://x.com/AlanShao111/status/2062637092212265368)、[12-28 不是女人变坏了 是时代变了](https://x.com/AlanShao111/status/2137447078578332105)、[12-27 薄肌不可能是稀缺的](https://x.com/AlanShao111/status/2137138267476881915)、[09-04 Backpack 邀请码回复（有邀请链接）](https://x.com/AlanShao111/status/2095783692690223583)

> 更多原帖链接见 [作品目录](works-catalog.md) 的 Top 20、§1.6、§1.7 与 [语料库](voice.md)；全部 **3,253 条**见 [`x_posts_2025-08-23_12-29.json`](data/x_posts_2025-08-23_12-29.json)。X 主力覆盖 2026-07-26～2026-12-29；早于 07-26 共 60 条，最早 2025-08-23，2025-08-23 之前为空，不能当全量历史。

## 3. YouTube（@alanshao1）

- 频道：[@alanshao1](https://www.youtube.com/@alanshao1)
- 频道 ID：[UCXVJGlfgnoEhZ94ZC57vGDQ](https://www.youtube.com/channel/UCXVJGlfgnoEhZ94ZC57vGDQ)
- [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCXVJGlfgnoEhZ94ZC57vGDQ)
- 最新[《你需要杠杆思维》](https://www.youtube.com/watch?v=RBP9Xl_uuc8)（2026-12-20，约 29 分钟，12-29 列表口径约 1.2 万观看）
- [孙宇晨对谈](https://www.youtube.com/watch?v=0Z-vhBvBmUY)（2026-10-09，约 4 小时 22 分，列表约 110 万观看）
- [《你需要黄毛思维》](https://www.youtube.com/watch?v=1KH8Y_r3Xy8)（2026-09-14）
- [《如何练出薄肌？训练、饮食、减脂一次讲透》](https://www.youtube.com/watch?v=vQp8G-BHnI8)（2026-09-01）
- [《为什么我劝所有男人练薄肌？》](https://www.youtube.com/watch?v=R4tI8LDeMPs)（2026-08-29）
- [《怎么找到下一个风口？我总结了一个方法》](https://www.youtube.com/watch?v=ascnT3pT33I)（2026-08-25）
- [《聊聊最近的“男性觉醒”》](https://www.youtube.com/watch?v=4Cvk5ob091g)（2026-08-19）
- [《美国真的有斩杀线吗？我去实地采访了》](https://www.youtube.com/watch?v=LN0kTWCmzxU)
- [《Tim 的成功是因为家境吗？》](https://www.youtube.com/watch?v=FGGISHtBatM)
- [《和美国 Cosplay 网红约会一天？！》](https://www.youtube.com/watch?v=I1Ed_hB3hHE)
- 全量 492 条精简列表：[`youtube_videos_492.json`](data/youtube_videos_492.json)；最新 15 条日期：[`youtube_latest15.json`](data/youtube_latest15.json)。2026-12-29 重抓：492 条与 RSS 15 条 ID/顺序均不变。

## 4. B 站

- 空间：[space.bilibili.com/4029133](https://space.bilibili.com/4029133)
- [国际尬聊合集（season 22544）](https://space.bilibili.com/4029133/lists/22544)
- [硬核 Vlog 系列（series 4218638）](https://space.bilibili.com/4029133/lists/4218638)
- [直播回放（211300）](https://space.bilibili.com/4029133/lists/211300)
- [与外国网友国际尬聊（1871047）](https://space.bilibili.com/4029133/lists/1871047)
- [趣味国际服游戏对线（1871046）](https://space.bilibili.com/4029133/lists/1871046)
- [盘点（吐槽）英语（1871048）](https://space.bilibili.com/4029133/lists/1871048)
- [当拜金女遇上超跑（1871049）](https://space.bilibili.com/4029133/lists/1871049)
- [动作示范（1871050）](https://space.bilibili.com/4029133/lists/1871050)
- [健身 101（1871051）](https://space.bilibili.com/4029133/lists/1871051)
- [《你需要杠杆思维》](https://www.bilibili.com/video/BV19QUHzoEzw)（2026-12-20）
- [《“火症”到底是什么？抗火该怎么做》](https://www.bilibili.com/video/BV1CJCjz1Evi)（2026-12-10）
- [《睡眠高于一切！7个方法优化睡眠》](https://www.bilibili.com/video/BV11uxy6NEh1)（2026-10-31）
- [《7000万到账，体验暴富人生》](https://www.bilibili.com/video/BV1CTHP66EaL)（2026-10-24）
- [《对话孙宇晨：年轻人如何抓住AI时代的机会？》](https://www.bilibili.com/video/BV1fcHD6cEw3)（2026-10-10；15,750 秒；2026-12-29 快照播放 2,398,159、弹幕 13,907）
- [《实地探访美国最大补剂工厂？！》](https://www.bilibili.com/video/BV1pvaz6eEr2)（2026-10-01；简介称受邀探访 Doctor's Best）
- [《如何练出薄肌？》](https://www.bilibili.com/video/BV1httT6LEfy)（2026-09-01）
- [《你需要黄毛思维》](https://www.bilibili.com/video/BV15ge76FE85)（2026-09-15）
- 全量快照（投稿/互动 2026-12-29 刷新，回放/系列沿用 2026-12-26）：空间视频列表枚举 679 条投稿（页面计数 682，差 3 条不补造）；9 个官方系列/合集全部存档（364 条记录、341 个去重 BV：215 投稿 + 126 回放）；图文 feed 抓到 86 条图文（2026-12-29 点赞合计 169,742，无发布日期）。679 条投稿播放合计 448,502,305、弹幕合计 2,078,981。逐条索引见 [B 站全档案](bilibili-archive.md)；机器可读见 [`bilibili_videos_805.json`](data/bilibili_videos_805.json)、[`bilibili_opus_86.json`](data/bilibili_opus_86.json)。

## 5. 抖音 / 小红书

- [抖音主号](https://www.douyin.com/user/MS4wLjABAAAAs4sP5aCndRqADm4J4d0XFNTP_o48ZFxG8qTYNtFv5yc)（页面自报粉丝约 362.2 万、作品 1,410；本包未取全）
- [抖音日常号（薄肌版）](https://www.douyin.com/user/MS4wLjABAAAAWs_hr_lEWQKM9FZLXbo7mjuJsOrj1Z0QkmJGRaK-Jk7GRYYpJ2820GNTiypaqqU4)
- 第三方 dated 32 条（含原视频 URL）：见 [`douyin_dated32.json`](data/douyin_dated32.json)（如 8-01 邪教小哥、9-01 薄肌教学、9-15 黄毛）。
- 抖音粉丝第三方（蝉妈妈，12 月检索）：主号约 363.0 万、日常号约 40.9 万（未作为精确统计）。
- 抖音口号 121 条样本：[`douyin_slogans121.json`](data/douyin_slogans121.json)。
- [小红书主页](https://www.xiaohongshu.com/user/profile/60dad9810000000020029dfb)（页面自报粉丝约 82 万、获赞与收藏约 461.4 万）
- 第三方小红书笔记归档（51 条含 URL）：[`xiaohongshu_dated51.json`](data/xiaohongshu_dated51.json)；2026-12-26 live 32 卡片：[`xiaohongshu_live32.json`](data/xiaohongshu_live32.json)。

## 6. 播客 / 采访 / 对谈 / X Space

| 等级 | 来源 | 日期/说明 |
|---|---|---|
| B | [Apple Podcasts《97. 对话邵艾伦 Alan，如何学习并掌握一门语言？》](https://podcasts.apple.com/us/podcast/97-%E5%AF%B9%E8%AF%9D%E9%82%B5%E8%89%BE%E4%BC%A6alan-%E5%A6%82%E4%BD%95%E5%AD%A6%E4%B9%A0%E5%B9%B6%E6%8E%8C%E6%8F%A1%E4%B8%80%E9%97%A8%E8%AF%AD%E8%A8%80/id1757354646?i=1000787441835) | 2026-09-02 上线（节目 id1757354646，episode i1000787441835） |
| B | [小宇宙《66. 十月｜共享老公、特斯拉、尊界刹车、邵艾伦孙宇晨长播客等》](https://www.xiaoyuzhoufm.com/episode/6ae2d4a797726cd46759800e) | 2026-10-23 前后录制，134 分钟；第三方讨论节目，非本人节目 |
| B | [ChainCatcher：BRT.Fit × 邵艾伦 X Space 预告](https://www.chaincatcher.com/zh-tw/article/2311430) | 2026-12-11 13:00 北京时间；Kevin Huang 对谈；送 Lean Club 手环 |
| B | [ChainCatcher 标签页：邵艾伦](https://www.chaincatcher.com/tags/%E9%82%B5%E8%89%BE%E4%BC%A6) | 相关新闻汇总 |
| B | [新榜《“薄肌教父”对话孙宇晨全网刷屏，孙学再添新理论》](https://newrank.cn/article/detail/34842) | 对谈刷屏的第三方复盘 |
| B | [SoPilot @AlanShao111 创作者榜](https://sopilot.net/zh/rank/creators/AlanShao111?range=7d&sort=growth) | 12-06/12-11 约 22 万粉、单日 +1.6K；12-29 深夜 FxTwitter 单帖 author 快照 234,890（第三方口径与 FxTwitter 不完全一致） |

## 7. 媒体观察与争议（二手，注意日期与口径）

| 等级 | 来源 | 关键信息 |
|---|---|---|
| B | [新周刊（搜狐转载）《现在的男大学生都在偷偷练薄肌》](https://www.sohu.com/a/1103796424_100024718) | 2026-11-19；薄肌=精瘦肌肉线条；他自称「薄肌教父」；相关词扩散 |
| B | [南风窗 / 中华网《练薄肌改命，先进了医院！得到薄肌，就得到了生活自由？》](https://news.china.com/socialgd/10000169/20261201/49922667.html)（分页 `..._2.html`） | 2026-12-01；称他本为英语博主、非健身业内人士；引央视新闻 10 月底报道：7 位网友跟风建群比拼，第一天 4 人腰部受伤就医；引「用薄肌换取 dating 自由」等 |
| B | [今日头条转载页](https://m.toutiao.com/article/7713833553619845668/) / [Zaker](http://app.myzaker.com/news/article.php?pk=6b09a8b7b15ec041d331e889) | 同篇/同议题转载；原文有时不可达 |
| B | [观察者网镜像：非凡油条《52万人爆仓后，新赌场开门了》](https://user.guancha.cn/main/content?id=1789638) | 2026-12-04/05 前后；比特币大跌后他补仓再跌、自嘲；「薄肌小子是战略储备资源」的后续嘲讽。原文在网易曾超时/404，引用为「转引/镜像」 |
| B | [南方+《反“优绩主义”，可能也是一种傲慢》](https://static.nfnews.com/content/202612/08/c13062491.html) | 2026-12-08；讨论他带火薄肌理论、初衷是提升身体与社交魅力，以及优绩主义争议 |

## 8. 第三方二手评论/拆解（仅启发，不是原话）

- [2aran：邵艾伦 × 孙宇晨对谈拆解](https://2aran.com/articles/research/topics/shao-ailun-justin-sun-interview) —— 称转写后收六条观点，本包未自行验证其转写，引用时标第三方。
- [虎扑讨论帖 643004750](https://bbs.hupu.com/643004750.html) —— 网友对「杠杆 = 内容、代码、资本、关系」的整理，非权威、非本人原话。
- [BT Fans 综述](https://www.btcfans.com/article/142766) —— 媒体化总结，非本人证词。

## 9. 许可与合规提示

- 第三方 `maxiaochaos/alan-shao-skill`、`alchaincyf/nuwa-skill`、`alchaincyf/zhangxuefeng-skill` 均为 MIT 许可；通知全文见仓库根目录 `THIRD_PARTY_NOTICES.md`，署名见 `CREDITS.md`。本仓库自有整理与写作部分使用 MIT（见 `LICENSE`），平台原内容版权归原作者/平台。
- 不含 cookie、session、API key、手机号、私信等；抓取均使用公开页面/公开接口。遇到登录墙或风控时应停止，不绕过。
- 引用平台内容遵守合理引用（短摘录 + 链接）；不要整段搬运他人视频/文章。
- 非官方粉丝项目，与邵艾伦本人及上述项目无隶属或背书关系；不冒充，不将推断说成本人观点。
