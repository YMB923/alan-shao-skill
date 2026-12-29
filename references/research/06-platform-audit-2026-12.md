# 06｜平台审计（主体快照 2026-12-26；X / B 站投稿 / YouTube 指标 2026-12-29 刷新）

> 这份审计说明每个平台**到底拿到了什么、没拿到什么、数据能支持什么结论**。写作时以本文件为口径，遇到冲突先看[原始数据](../data/)与[来源清单](../sources.md)。

| 平台 | 账号 | 本次实得 | 覆盖时间 | 口径/限制 | 机器文件 |
|---|---|---|---|---|---|
| [X](https://x.com/AlanShao111) | [@AlanShao111](https://x.com/AlanShao111) | **3,253 条本人帖**（去重 4,657 中过滤；含 1,578 回复、157 引用、294 带媒体） | 最早 2025-08-23；主力 2026-07-26～2026-12-29 | 匿名游标到 07-25 耗尽；12-26 后新增 41 条经 Nitter 公开页找 ID；晚间再从 Nitter 时间线发现并回源 FxTwitter 47 条缺口帖（其中 10 条早于 07-26）；深夜用 Nitter 全时间线（原帖流 86 页 + 回复流 367 页）再补 51 条（3 回复、18 引用、14 带媒体，50 条早于 07-26，最早 2025-08-23）。2025-08-23 之前未取到；Nitter 翻完后 429、Cloudflare 验证未通过，未绕开。粉丝 **234,890**、statuses 3,453、following 178、likes 1,917、media 307（12-29 深夜单帖 author 快照；statuses 比快照高约 200，未对账） | [`x_posts_2025-08-23_12-29.json`](../data/x_posts_2025-08-23_12-29.json) |
| [B 站](https://space.bilibili.com/4029133) | [UID 4029133](https://space.bilibili.com/4029133) | 679 投稿 + 126 直播回放 = 805 视频条目；86 图文；9 栏目 364 记录/341 去重 BV | 投稿 2018-03-24～2026-12-20；回放 2021-12-02～2024-03-05 | 12-29 重抓投稿/图文无增减；空间页头 682 视频，差 3 条未找到不补；图文 feed 无日期；投稿播放 448,502,305、弹幕 2,078,981、opus 赞 169,742 为 12-29 快照，126 回放/系列沿用 12-26 | [`bilibili_videos_805.json`](../data/bilibili_videos_805.json)、[`bilibili_opus_86.json`](../data/bilibili_opus_86.json) |
| [YouTube](https://www.youtube.com/@alanshao1) | [@alanshao1](https://www.youtube.com/@alanshao1) | 492 条列表；最新 15 条 RSS 带日期 | 12-29 重抓 492 条与 15 条 ID/顺序不变；最新 2026-12-20；老列表缺日期 | 观看数为平台近似值；RSS≠全部新视频；没有字幕/简介全量 | [`youtube_videos_492.json`](../data/youtube_videos_492.json)、[`youtube_latest15.json`](../data/youtube_latest15.json) |
| [抖音](https://www.douyin.com/user/MS4wLjABAAAAWs_hr_lEWQKM9FZLXbo7mjuJsOrj1Z0QkmJGRaK-Jk7GRYYpJ2820GNTiypaqqU4) | [AlanShao1](https://www.douyin.com/user/MS4wLjABAAAAs4sP5aCndRqADm4J4d0XFNTP_o48ZFxG8qTYNtFv5yc) / [日常号](https://www.douyin.com/user/MS4wLjABAAAAWs_hr_lEWQKM9FZLXbo7mjuJsOrj1Z0QkmJGRaK-Jk7GRYYpJ2820GNTiypaqqU4) | 32 条 dated 样本 + 121 条口号；页面自报作品 1,410 | 样本不等距；12-29 未重抓 | 第三方样本；未取全 1,410；页面粉丝约 362.2 万（自报 7 月检索蝉妈妈约 363.0 万） | [`douyin_dated32.json`](../data/douyin_dated32.json)、[`douyin_slogans121.json`](../data/douyin_slogans121.json) |
| [小红书](https://www.xiaohongshu.com/user/profile/60dad9810000000020029dfb) | [49399274922](https://www.xiaohongshu.com/user/profile/60dad9810000000020029dfb) | live 32 卡片 + 第三方 51 条 dated | live 2026-12-26；历史 2026-08 以后为主；12-29 未重抓 | 样本；第三方归档只作旁证；粉丝口径 82 万 vs 82.5 万，未精确统一 | [`xiaohongshu_live32.json`](../data/xiaohongshu_live32.json)、[`xiaohongshu_dated51.json`](../data/xiaohongshu_dated51.json) |
| 播客/媒体 | — | 2 个播客/对谈条目 + 5 条媒体观察等 | 2026-09～12 | 二手；本人未逐字转录，不把嘉宾/评论者观点算本人；仅在 [来源清单](../sources.md) 留链接 | 无独立 JSON |

## 数据能支持 / 不能支持的结论

- **能支持**：2026 年 7 月下旬–12 月（X 延伸至 12-29）他在 [X](01-x-observations.md)/ [B 站](02-bilibili-observations.md)/ [YouTube](03-youtube-observations.md) 的核心议题、爆款内容、语气、栏目演变；补档还能旁证 2025-08-23 账号起点、2025-09～2026-02 的比特币立场与 2026-06 等早期帖；B 站整段生涯的标题/播放/时间/时长（见 [B 站全档案](../bilibili-archive.md)）。
- **不能支持**：2025-08-23～2026-07-25 的 X 完整观点（只有零散 60 条补档，2025-08-23 之前没有取到），不能说覆盖了这段；抖音 1,410 条的完整内容/时间；抖音/小红书 12-26 之后的变化；小红书全量；所有平台的实时粉丝与实时互动；任何未公开的收入/投资仓位/私人关系。

## 关键数字核对

- [B 站空间](https://space.bilibili.com/4029133)页面 682 投稿 vs 实得 **679**；投稿 **120.2 小时** + 回放 **266.0 小时**；不要混成投稿时长（见 [B 站全档案](../bilibili-archive.md)）。
- B 站官方系列去重 **341 BV = 215 投稿 + 126 回放**；不要写成 341 条投稿。679 投稿中 **215 进入系列**、**464 未进系列**（679−215）。
- X 过滤前 **4,657 条**去重记录，其中 **3,253 条本人**；3,253 中回复 1,578（48.5%），引用 157，带媒体 294（`media.all` 口径；见[数据口径](01-x-observations.md)）。12-29 先新增 41 条，晚间再补 47 条缺口帖（37 回复、9 引用、3 带媒体；其中 10 条早于 07-26），深夜第三轮再补 51 条（3 回复、18 引用、14 带媒体；50 条早于 07-26，最早 2025-08-23）。[《2027 年国内年轻人最爽的生活方式》](https://x.com/AlanShao111/status/2137070724552806867) 1,824 赞仍排全窗口第 20；补档最高赞是[「不是女人变坏了 是时代变了」](https://x.com/AlanShao111/status/2137447078578332105) 432 赞，深夜 51 条里最高是[「出差也得健身，没钱更得囤比特币。」](https://x.com/AlanShao111/status/1988466625318629629) 152 赞。
- 对谈：[B 站 10-10 上线](https://www.bilibili.com/video/BV1fcHD6cEw3)，15,750 秒，2,398,159 播放，13,907 弹幕（2026-12-29 快照）；[YouTube 10-09 上线](https://www.youtube.com/watch?v=0Z-vhBvBmUY)，列表约 110 万观看；[X 主推帖](https://x.com/AlanShao111/status/2108406850727076182) 46,751 赞。三者口径不同，不互相加总。

## 合规与使用

- 公开页面/公开接口快照；不含 cookie、session、密钥、手机号或私信。
- 原文只做短摘录并附出处；完整平台内容请回原平台。
- 数据与第三方材料许可见 [CREDITS.md](../../CREDITS.md)、[THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md)、[references/sources.md](../sources.md)。
