# 04｜抖音 / 小红书观察（样本，不是全量）

> 抖音与小红书有较强的登录/签名限制；本包只收公开可见的样本与第三方归档，**不冒充全量**。快照 2026-12-26；2026-12-29 的 v1.3.0 / v1.4.0 / v1.5.0 未重新抓取抖音/小红书，以下仍为 12-26 样本口径。

## 抖音

- 主号「邵艾伦Alan」，抖音号 **AlanShao1**，[公开主页](https://www.douyin.com/user/MS4wLjABAAAAs4sP5aCndRqADm4J4d0XFNTP_o48ZFxG8qTYNtFv5yc)。2026-12-26 页面自报：关注 5,094、粉丝约 **362.2 万**、获赞约 4,571.1 万（网页四舍五入显示）；**作品 1,410**，IP 属地湖北，简介指向小号与口语课。
- 日常号「邵艾伦日常（薄肌版）」：[主页](https://www.douyin.com/user/MS4wLjABAAAAWs_hr_lEWQKM9FZLXbo7mjuJsOrj1Z0QkmJGRaK-Jk7GRYYpJ2820GNTiypaqqU4)。第三方检索口径约 40.9 万粉，未作为精确统计。
- 页面脚本拦截/签名限制：直接页面只拿到 759 字节外壳；可访问性浏览器第一次加载到第一页作品后，继续滚动或改游标未能稳定得到后续页。第三方蝉妈妈口径主号约 363.0 万（12 月检索），与本包页面快照 362.2 万大致同量级。
- 数据文件：[`douyin_dated32.json`](../data/douyin_dated32.json)（第三方整理的 **32 条带日期/链接**样本，含 08-01 邪教小哥、09-01 薄肌教学、09-15 黄毛等）；`douyin_dated32` 是样本，不是 1,410 条全量。
- [`douyin_slogans121.json`](../data/douyin_slogans121.json)：**121 条**短口号样本，如「睡眠第一‼️」「做复利的事情」「被嘲笑说明你做对了」「年轻人版本答案」「薄肌是对嘞」；这些更像日常号的轻量立人设内容，不宜单独当系统观点。
- 抖音主号的内容与 B 站/YouTube 高度重叠：[孙宇晨对谈](https://www.bilibili.com/video/BV1fcHD6cEw3)、[薄肌教学](https://www.bilibili.com/video/BV1httT6LEfy)、[黄毛思维](https://www.bilibili.com/video/BV15ge76FE85)、[睡眠](https://www.bilibili.com/video/BV11uxy6NEh1)、[探访](https://www.bilibili.com/video/BV1pvaz6eEr2)等；日更/短视频负责触点，长视频/直播负责深度。**页面显示 1,410 件作品，本包未取全，任何「抖音已有 1,410 条全部入库」的说法都不实。**

## 小红书

- 账号「邵艾伦Alan」，小红书号 **49399274922**，[主页](https://www.xiaohongshu.com/user/profile/60dad9810000000020029dfb)。2026-12-26 页面自报：关注 3,137、粉丝约 82 万（第三方口径 82.5 万）、获赞与收藏约 **461.4 万**；简介「国际尬聊第一人，拒绝哑巴英语；美国生活十年｜雅思口语满分；真正懂口语的老师」等，属本人自述。
- [`xiaohongshu_live32.json`](../data/xiaohongshu_live32.json)：2026-12-26 公开主页首屏/SSR 可见的 **32 张笔记卡片**（标题、点赞文本、封面、置顶标记等）。头部两篇置顶点赞 10 万+、6.6 万+；其余从[《你需要杠杆思维》](https://www.xiaohongshu.com/user/profile/60dad9810000000020029dfb)到马斯克餐厅等（原始卡片数组含标题，本包不造假 ID）。
- [`xiaohongshu_dated51.json`](../data/xiaohongshu_dated51.json)：第三方整理的 **51 条含 URL 历史笔记**（2026-08 以后为主），作为补样；并非完整历史。
- 观察：[小红书主页](https://www.xiaohongshu.com/user/profile/60dad9810000000020029dfb)标题大量复用[主视频](https://www.bilibili.com/video/BV19QUHzoEzw)标题，正文往往只有标题/空正文/标签；更像「把长视频的封面与标题搬来占位」，不是单独写一套小红书文风。是否每条都为本人发布无法逐条独立核验，第三方归档只作旁证。

## 结论与边界

- 两平台都能证明「多平台矩阵」存在，并提供了轻内容样本（口号/标题/图文封面），但**本包没有抖音、小红书全量数据**。
- 对 2026 年破圈时间的判断主要用 [X](01-x-observations.md) + [B 站](02-bilibili-observations.md) + [YouTube](03-youtube-observations.md) 一手时间；抖音/小红书只做补充。
- 本包不含任何平台 cookie、session、签名算法密钥或登录态；以后若用登录态补全，应遵守平台条款并标明样本范围与抓取时间。
