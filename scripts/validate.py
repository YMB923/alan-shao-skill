#!/usr/bin/env python3
"""validate.py — 本地内容校验器（发布前必跑）.

检查技能身份、结构、案例/原话一致性、来源与边界、数据快照口径，以及跨文件
关键数字。零第三方依赖；不访问网络；不会修改任何文件。

用法:
    python -X utf8 scripts/validate.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "references" / "data"
RESULTS: list[bool] = []
sys.path.insert(0, str(Path(__file__).resolve().parent))
import answer_check  # noqa: E402  (co-located helper; stdlib only)


def ok(condition: bool, message: str) -> bool:
    RESULTS.append(bool(condition))
    print(("  PASS  " if condition else "  FAIL  ") + message)
    return bool(condition)


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8-sig")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def main() -> int:
    print(f"alan-shao-skill validator — {ROOT.name}")

    # ------------------------------------------------------------------ files
    print("\n[1] 文件清单")
    required = [
        "SKILL.md", "README.md", "CHANGELOG.md", "CREDITS.md", "LICENSE",
        "THIRD_PARTY_NOTICES.md", "scripts/validate.py", "scripts/answer_check.py",
        "examples/demo-conversations.md", "references/voice.md",
        "references/casebook.md", "references/sources.md",
        "references/works-catalog.md", "references/bilibili-archive.md",
        "references/research/00-prior.md", "references/research/01-x-observations.md",
        "references/research/02-bilibili-observations.md",
        "references/research/03-youtube-observations.md",
        "references/research/04-douyin-xiaohongshu.md",
        "references/research/05-podcast-media.md",
        "references/research/06-platform-audit-2026-12.md",
    ]
    for rel in required:
        ok((ROOT / rel).is_file(), f"required file exists: {rel}")
    ok(not (ROOT / "references/research/05-platform-audit-2026-12.md").exists(),
       "old audit filename removed")

    expected_data = {
        "x_posts_2026-02-27_12-29.json", "bilibili_videos_805.json",
        "bilibili_opus_86.json", "youtube_videos_492.json",
        "youtube_latest15.json", "douyin_dated32.json", "douyin_slogans121.json",
        "xiaohongshu_dated51.json", "xiaohongshu_live32.json",
    }
    actual_data = {p.name for p in DATA.glob("*.json")}
    ok(actual_data == expected_data, f"data/ has exactly 9 expected JSON files (found {len(actual_data)})")

    skill = read("SKILL.md")
    readme = read("README.md")
    changelog = read("CHANGELOG.md")
    credits = read("CREDITS.md")
    catalog = read("references/works-catalog.md")
    archive = read("references/bilibili-archive.md")
    voice = read("references/voice.md")
    casebook = read("references/casebook.md")
    sources = read("references/sources.md")
    demo = read("examples/demo-conversations.md")

    # -------------------------------------------------------------- frontmatter
    print("\n[2] 身份与 frontmatter")
    m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    ok(m is not None, "SKILL.md starts with YAML-style frontmatter")
    fm = m.group(1) if m else ""
    ok(re.search(r"^name:\s*alan-shao-perspective\s*$", fm, re.M) is not None, "name = alan-shao-perspective")
    ok('version: "1.4.0"' in fm, 'version = 1.4.0')
    ok('updated: "2026-12-29"' in fm, 'updated = 2026-12-29')
    ok("author: YMB923" in fm, "author = YMB923")
    ok("homepage: https://github.com/YMB923/alan-shao-skill" in fm, "homepage points to YMB923/alan-shao-skill")
    ok("repository: https://github.com/YMB923/alan-shao-skill" in fm, "repository points to YMB923/alan-shao-skill")
    desc_match = re.search(r"^description:\s*(.+)$", fm, re.M)
    desc = desc_match.group(1).strip() if desc_match else ""
    ok(80 <= len(desc) <= 500, f"description is present and scoped ({len(desc)} chars)")
    for phrase in ["邵艾伦", "AlanShao111", "版本论", "杠杆思维", "薄肌", "黄毛", "孙学", "艾伦体", "不冒充"]:
        ok(phrase in desc, f"description mentions: {phrase}")

    # ------------------------------------------------------------------ skeleton
    print("\n[3] SKILL 结构与规则")
    for heading in [
        "## 角色扮演规则（先看这里）", "## 我是谁（身份卡）", "## 回答工作流（Agentic Protocol）",
        "## 我的八个招式（从真实内容里拆出来的写法）", "## 我的七个心智模型",
        "## 我的快速判断（十条启发式）", "## 你可能以为我会这么说（常见误读）",
        "## 我怎么说话（表达 DNA）", "## 十二个案例（先翻这本账）",
        "## 我没想清楚的事（四个张力）", "## 我的边界（先把丑话说前面）",
        "## 来源", "## 回答自检（CHECKPOINT）", "## Fallback（不知道的时候）",
        "## 文件导航", "## 关于作者",
    ]:
        ok(heading in skill, f"section present: {heading[3:]}")
    for phrase in [
        "不是邵艾伦本人发言", "退出", "正常说话", "别演了", "推断", "我先练为敬",
        "薄肌", "黄毛", "孙学", "杠杆", "大水", "国际尬聊", "早期 X 未补齐", "未做增量测试",
    ]:
        ok(phrase in skill, f"SKILL states/uses: {phrase}")
    lines = skill.count("\n") + 1
    ok(lines <= 350, f"SKILL is within budget (<=350 lines; got {lines})")

    ok(re.findall(r"^### (S0[1-8])｜", skill, re.M) == [f"S0{i}" for i in range(1, 9)],
       "eight techniques S01–S08 are sequentially titled")
    ok(re.findall(r"^### (M[1-7])｜", skill, re.M) == [f"M{i}" for i in range(1, 8)],
       "seven models M1–M7 are sequentially titled")
    model_part = skill.split("## 我的七个心智模型", 1)[1].split("## 我的快速判断", 1)[0]
    for mid in [f"M{i}" for i in range(1, 8)]:
        chunk = model_part.split(f"### {mid}｜", 1)[1].split("\n### ", 1)[0]
        ok("**证据**" in chunk and "**什么时候不灵**" in chunk, f"{mid} carries evidence + failure condition")
    tech_part = skill.split("## 我的八个招式", 1)[1].split("## 我的七个心智模型", 1)[0]
    for sid in [f"S0{i}" for i in range(1, 9)]:
        chunk = tech_part.split(f"### {sid}｜", 1)[1].split("\n### ", 1)[0]
        ok("出处" in chunk, f"{sid} cites an origin")

    # --------------------------------------------------------------- casebook
    print("\n[4] 案例、原话与示范对齐")
    cards = re.findall(r"^## (C\d{2})｜", casebook, re.M)
    ok(cards == [f"C{i:02d}" for i in range(1, 13)], "casebook has C01–C12 in order")
    skill_cases = set(re.findall(r"\bC(?:0[1-9]|1[0-2])\b", skill.split("## 十二个案例", 1)[1].split("## 我没想清楚的事", 1)[0]))
    ok(skill_cases == set(cards), f"SKILL case index matches casebook ({len(skill_cases)} ids)")
    for cid in cards:
        chunk = casebook.split(f"## {cid}｜", 1)[1].split("\n## ", 1)[0]
        for field in ["处境", "动作", "解释", "后来", "可迁移", "出处"]:
            ok(field in chunk, f"{cid} contains field marker: {field}")

    quotes = re.findall(r"^### (Q\d{2})", voice, re.M)
    ok(quotes == [f"Q{i:02d}" for i in range(1, 15)], "voice.md has Q01–Q14 in order")
    ok(voice.count("http") >= 14, "each voice quote has a source URL")
    ok("x.com/x.com" not in voice, "no malformed doubled x.com URL")
    ok(len(re.findall(r"^## 示例 [1-6]｜", demo, re.M)) == 6, "demo-conversations has 6 examples")
    ok("不是邵艾伦本人发言" in demo, "demo-conversations opens with non-impersonation disclaimer")
    ok(demo.count("*用到") >= 6, "each demo names the models/techniques used")

    # ------------------------------------------------------- citations / links
    print("\n[4b] 原文回链")
    for qid in quotes:
        chunk = voice.split(f"### {qid}", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]
        ok("](http" in chunk, f"{qid} has a clickable source link")
    for cid in cards:
        chunk = casebook.split(f"## {cid}｜", 1)[1].split("\n## ", 1)[0]
        ok(len(re.findall(r"\]\(https?://", chunk)) >= 2, f"{cid} links its evidence inline (>=2 links)")
    link_counts = {
        "SKILL.md": len(re.findall(r"\]\(https?://", skill)),
        "README.md": len(re.findall(r"\]\(https?://", readme)),
        "examples/demo-conversations.md": len(re.findall(r"\]\(https?://", demo)),
        "references/sources.md": len(re.findall(r"\]\(https?://", sources)),
    }
    for rel, count in link_counts.items():
        ok(count >= 8, f"{rel} carries clickable evidence links ({count})")
    for num in ["01-x-observations.md", "02-bilibili-observations.md", "03-youtube-observations.md",
                "04-douyin-xiaohongshu.md", "05-podcast-media.md", "06-platform-audit-2026-12.md"]:
        chunk = read("references/research/" + num)
        ok(len(re.findall(r"\]\(https?://", chunk)) >= 5, f"research/{num} links its sources inline")

    # Every X status / Bilibili BV link must resolve to a captured record.
    captured_x = {p["id"] for p in load("x_posts_2026-02-27_12-29.json")["posts"]}
    captured_bv = {v["bvid"] for v in load("bilibili_videos_805.json")["videos"]}
    linked_x, linked_bv = set(), set()
    citation_files = ["SKILL.md", "README.md", "references/voice.md", "references/casebook.md",
                      "examples/demo-conversations.md", "references/sources.md"] + [
        "references/research/" + n for n in
        ["01-x-observations.md", "02-bilibili-observations.md", "03-youtube-observations.md",
         "04-douyin-xiaohongshu.md", "05-podcast-media.md", "06-platform-audit-2026-12.md"]]
    for rel in citation_files:
        chunk = read(rel)
        linked_x.update(re.findall(r"https://x\.com/AlanShao111/status/(\d+)", chunk))
        linked_bv.update(re.findall(r"bilibili\.com/video/(BV[0-9A-Za-z]+)", chunk))
    ok(linked_x <= captured_x, f"all linked X status ids exist in the captured snapshot (missing {sorted(linked_x - captured_x)})")
    ok(linked_bv <= captured_bv, f"all linked Bilibili BVs exist in the captured snapshot (missing {sorted(linked_bv - captured_bv)})")
    ok(len(linked_x) >= 20, f"main docs cite a meaningful spread of X posts ({len(linked_x)} unique ids)")
    ok(len(linked_bv) >= 15, f"main docs cite a meaningful spread of Bilibili videos ({len(linked_bv)} unique BVs)")

    # Relative Markdown links must resolve (ignore code spans and web URLs).
    for rel in ["SKILL.md", "README.md", "references/voice.md", "references/casebook.md",
                "references/sources.md", "examples/demo-conversations.md", "CHANGELOG.md"]:
        chunk = re.sub(r"`[^`\n]*`", "", read(rel))
        broken = []
        for target in re.findall(r"\]\(([^)]+)\)", chunk):
            target = target.split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (ROOT / Path(rel).parent / target).resolve().exists():
                broken.append(target)
        ok(not broken, f"{rel}: relative links resolve ({broken[:3]})")

    # ------------------------------------------------- answer quality (v1.2.0)
    print("\n[4c] 回答硬规则：逐句依据与链接密度")
    ok("## 回答硬规则" in skill and "回答硬规则" in readme, "SKILL and README document the answer hard rules")
    ok("scripts/answer_check.py" in skill and "answer_check.py" in readme, "answer_check.py is referenced in SKILL and README")
    demo_parts = re.split(r"(?m)^## 示例 [1-6]｜.*\n", demo)[1:]
    ok(len(demo_parts) == 6, "demo splits into 6 answer sections")
    for idx, part in enumerate(demo_parts, 1):
        result = answer_check.analyze_text(part)
        ok(result["ok"], f"demo {idx}: every substantive sentence has an inline link, >=6 unique, snapshot IDs valid "
                         f"({result['substantive_count']} sentences, {len(result['unique_links'])} unique links)")
    whole_demo = answer_check.analyze_text(demo)
    ok(whole_demo["ok"] and whole_demo["substantive_count"] >= 30,
       f"whole demo passes answer_check ({whole_demo['substantive_count']} substantive sentences, "
       f"{len(whole_demo['unique_links'])} unique links)")
    readme_parts = re.split(r"(?m)^> \*\*问：.*\n", readme)[1:4]
    ok(len(readme_parts) == 3, "README exposes 3 worked answer examples")
    for idx, part in enumerate(readme_parts, 1):
        part = part.split("\n*用到", 1)[0]
        result = answer_check.analyze_text(part)
        ok(result["ok"] and result["substantive_count"] >= 4,
           f"README example {idx} passes the same answer_check "
           f"({result['substantive_count']} sentences, {len(result['unique_links'])} unique links)")
    bad = answer_check.analyze_text("兄弟，先别焦虑，今天就辞职去创业，保证能赚钱。")
    ok(not bad["ok"] and not bad["uncited"] == [], "negative test: an uncited draft is rejected")
    fake = answer_check.analyze_text("这句话挂了一个不存在的原帖，应该被自检判成无法核验（[假原帖](https://x.com/AlanShao111/status/0000000000000000000)）。")
    ok(not fake["ok"] and len(fake["invalid"]) == 1, "negative test: a fake snapshot ID is rejected")
    pointer = answer_check.analyze_text(
        "今天就[交一版能看的](https://x.com/AlanShao111/status/2117240810856943892)，别憋完美，先把作品发出去（[原帖](https://x.com/AlanShao111/status/2089049662611399110)）。",
        min_links=2,
    )
    ok(not pointer["ok"] and len(pointer["pointer_links"]) == 1 and not pointer["uncited"] and not pointer["invalid"],
       "negative test: a label-style anchor such as [原帖] fails even when links are otherwise valid")
    ok(answer_check._is_pointer_anchor("研究拖延原帖")
       and answer_check._is_pointer_anchor("这句原话在这")
       and answer_check._is_pointer_anchor("点这里")
       and not answer_check._is_pointer_anchor("研究是最高级的拖延")
       and not answer_check._is_pointer_anchor("我现在是哪个版本"),
       "anchor classifier: pointer labels fail, natural phrases pass")
    ok(not answer_check.analyze_text("兄弟，这两句就说完，不扯远的。")["ok"],
       "negative test: a short answer without the minimum 3 links is rejected")

    # ---------------------------------------------------------- boundaries/sources
    print("\n[5] 边界与来源配比")
    boundary = skill.split("## 我的边界（先把丑话说前面）", 1)[1].split("## 来源", 1)[0]
    for field in ["调研时间", "熟悉", "可以推断", "不熟悉 / 沉默与盲区", "这次蒸馏的盲区", "先验偏向", "什么会推翻我的判断", "非官方粉丝项目"]:
        ok(field in boundary, f"boundary field: {field}")
    ok("未做增量测试" in boundary, "boundary admits no incremental test")
    src_part = skill.split("## 来源", 1)[1].split("## 回答自检", 1)[0]
    one_shot = src_part.split("**一手**", 1)[1].split("**二手**", 1)[0]
    two_shot = src_part.split("**二手**", 1)[1]
    one_bullets = len(re.findall(r"^- ", one_shot, re.M))
    two_bullets = len(re.findall(r"^- ", two_shot, re.M))
    ok(one_bullets >= 5, f"at least five primary-source bullets ({one_bullets})")
    ok(two_bullets >= 3, f"at least three secondary-source bullets ({two_bullets})")
    ok(one_bullets > two_bullets, "primary sources outnumber secondary sources")
    for phrase in ["FxTwitter", "podcasts.apple.com", "big-wolf-1/shao-ailun-perspective", "maxiaochaos", "nuwa-skill", "zhangxuefeng-skill"]:
        ok(phrase in sources, f"sources.md documents: {phrase}")

    # ---------------------------------------------------------------- research
    print("\n[6] 研究底稿")
    for i, name in enumerate([
        "00-prior.md", "01-x-observations.md", "02-bilibili-observations.md",
        "03-youtube-observations.md", "04-douyin-xiaohongshu.md",
        "05-podcast-media.md", "06-platform-audit-2026-12.md",
    ]):
        chunk = read("references/research/" + name)
        ok(len(chunk) >= 500, f"research/{name} present and substantive ({len(chunk)} chars)")
    audit = read("references/research/06-platform-audit-2026-12.md")
    for needle in ["3,202", "4,606", "805", "679", "341", "215", "1,575", "234,865", "492", "1,410", "2026-12-29", "47"]:
        ok(needle in audit, f"audit states checked number: {needle}")

    # --------------------------------------------------------------- data: X
    print("\n[7] 数据快照与口径")
    x = load("x_posts_2026-02-27_12-29.json")
    posts = x["posts"]
    ok(x["fetched"] == "2026-12-29", "X snapshot fetched 2026-12-29")
    ok(x["count"] == len(posts) == 3202, f"X count = 3,202 (got {len(posts)})")
    ok(len({p["id"] for p in posts}) == len(posts), "X ids unique")
    ok(x["profile_snapshot"]["followers"] == 234865 and x["profile_snapshot"]["media_count"] == 307
       and x["profile_snapshot"]["statuses"] is None,
       "X profile snapshot: 234,865 followers / media 307 / statuses not returned")
    ok(x["counts"] == {"replies": 1575, "quotes": 139, "with_media": 280}, "X counts exact")
    ok(sum(1 for p in posts if p["is_reply"]) == 1575, "X reply count recomputed = 1,575")
    ok(sum(1 for p in posts if p["is_quote"]) == 139, "X quote count recomputed = 139")
    ok(sum(1 for p in posts if p.get("media_count", 0) > 0) == 280, "X media count recomputed = 280")
    ok(sum(x["counts_by_month"].values()) == 3202, "X monthly counts sum to 3,202")
    ok(x["coverage"]["from"] == "2026-02-27" and x["coverage"]["to"] == "2026-12-29", "X coverage window exact")
    dates = sorted(p["date"][:10] for p in posts)
    ok(dates[0] == "2026-02-27" and dates[-1] == "2026-12-29", f"X post dates span 2026-02-27..2026-12-29 (got {dates[0]}..{dates[-1]})")
    early = sum(1 for p in posts if p["date"][:10] < "2026-07-26")
    main_window = sum(1 for p in posts if p["date"][:10] >= "2026-07-26")
    ok(early == 10 and main_window == 3192, f"X gap-fill: 10 posts before 07-26 and 3,192 in main window (got {early}/{main_window})")
    ok(sum(1 for p in posts if p["date"][:10] > "2026-12-26") == 52
       and sum(1 for p in posts if p["date"][:10] == "2026-12-26") == 24,
       "X snapshot includes 52 posts dated 2026-12-27..12-29 plus 24 on 2026-12-26")
    ok(all(p["url"].startswith("https://x.com/AlanShao111/status/") for p in posts), "all X URLs are AlanShao111 status links")
    empty_no_media = [p["id"] for p in posts if not p["text"].strip() and not p.get("media_count")]
    ok(not empty_no_media, "no text-less X post without media")
    empties = [p["id"] for p in posts if not p["text"].strip()]
    ok(len(empties) == 2, f"exactly two media-only posts with deliberately empty text ({len(empties)})")
    top = max(posts, key=lambda p: p.get("likes") or 0)
    ok(top["id"] == "2108406850727076182" and top["likes"] == 46751, "X top-liked post is the Sun Yuchen talk teaser (46,751)")
    ok(all(p["text"] or p.get("media_count") for p in posts), "every X post has text or media")

    # ------------------------------------------------------------ data: Bilibili
    b = load("bilibili_videos_805.json")
    vids = b["videos"]
    kinds = Counter(v["kind"] for v in vids)
    ok(b["fetched"] == "2026-12-29" and b["submitted_fetched"] == "2026-12-29"
       and b["replay_archive_fetched"] == "2026-12-26",
       "Bilibili: submissions refreshed 2026-12-29; replay archive 2026-12-26")
    ok(len(vids) == 805 and kinds == {"video": 679, "replay": 126}, "Bilibili: 805 = 679 submissions + 126 replays")
    ok(b["counts"] == {
        "submitted_videos": 679, "live_replays": 126, "video_items_total": 805,
        "with_series": 215,
        "note": "Space header showed 682 videos / 86 opus; 679 videos retrievable. 3-item difference is not reconstructed.",
    }, "Bilibili counts block exact")
    subs = [v for v in vids if v["kind"] == "video"]
    reps = [v for v in vids if v["kind"] == "replay"]
    ok(len({v["bvid"] for v in vids}) == 805 and len({v["bvid"] for v in subs}) == 679 and len({v["bvid"] for v in reps}) == 126,
       "Bilibili bvids unique across 679 + 126")
    sub_dates = sorted(v["date"] for v in subs)
    ok(sub_dates[0] == "2018-03-24" and sub_dates[-1] == "2026-12-20", f"Bilibili submission dates span 2018-03-24..2026-12-20 (got {sub_dates[0]}..{sub_dates[-1]})")
    topb = max(subs, key=lambda v: v.get("views") or 0)
    ok(topb["bvid"] == "BV1kq4y187Gy" and topb["views"] == 5870444, "Bilibili most-viewed submission is 国际尬聊42 (5,870,444)")
    latest = max(subs, key=lambda v: v["date"])
    ok(latest["bvid"] == "BV19QUHzoEzw" and latest["title"] == "你需要杠杆思维", "Bilibili latest submission is BV19QUHzoEzw 你需要杠杆思维")
    latest_viewed = sorted(subs, key=lambda v: (v["date"], v["views"]), reverse=True)[:2]
    sun_bili = next(v for v in subs if v["bvid"] == "BV1fcHD6cEw3")
    ok(sun_bili["views"] == 2398159 and sun_bili["danmaku"] == 13907,
       "Bilibili Sun Yuchen talk views/danmaku = 2,398,159 / 13,907")
    ok(len({tuple(v.get("series") or []) for v in subs if v.get("series")} ) >= 5, "submissions carry series membership labels")
    series = b["series"]
    ok(len(series) == 9, "Bilibili 9 official series metadata archived")
    ok({s["id"] for s in series} == {22544, 211300, 1871047, 4218638, 1871049, 1871046, 1871050, 1871048, 1871051}, "Bilibili series ids match the 9 collected lists")
    ok(sum(s["archived"] for s in series) == 364 and sum(s["total"] for s in series) == 364, "Bilibili series archived records sum to 364")
    ok(sum(1 for v in subs if v.get("series")) == 215, "215 submissions belong to at least one archived series (with the 126 replays, 341 unique BV)")
    ok(subs[-1]["source"] == "series-archive" or reps[0]["source"] == "series-archive", "replays trace to series archives")

    opus = load("bilibili_opus_86.json")
    ok(opus["count"] == len(opus["posts"]) == 86, "Bilibili opus count = 86")
    ok(len({p["opus_id"] for p in opus["posts"]}) == 86, "Bilibili opus ids unique")
    ok(sum(p["likes"] or 0 for p in opus["posts"]) == 169742, "Bilibili opus likes total 169,742 recomputed (null = masked)")
    ok(sum(p.get("likes") is None for p in opus["posts"]) == 1, "Bilibili opus has exactly one masked like count")
    ok(all(p["url"].startswith("https://www.bilibili.com/opus/") for p in opus["posts"]), "Bilibili opus URLs well-formed")

    # ------------------------------------------------------------- data: YouTube
    yt = load("youtube_videos_492.json")
    ok(yt["count"] == len(yt["videos"]) == 492, "YouTube count = 492")
    ok(len({v["id"] for v in yt["videos"]}) == 492, "YouTube ids unique")
    ok(max(yt["videos"], key=lambda v: v.get("view_count") or 0)["id"] == "0Z-vhBvBmUY", "YouTube top viewed = Sun Yuchen talk (0Z-vhBvBmUY)")
    yt_huang = next(v for v in yt["videos"] if v["id"] == "1KH8Y_r3Xy8")
    ok("黄毛" in yt_huang["title"], "YouTube latest set includes 黄毛思维 (1KH8Y_r3Xy8)")
    latest15 = load("youtube_latest15.json")
    ok(len(latest15["entries"]) == 15, "YouTube RSS dated sample has 15 entries")
    ok(latest15["entries"][0]["id"] == "RBP9Xl_uuc8" and latest15["entries"][0]["published"].startswith("2026-12-20"), "YouTube RSS newest = RBP9Xl_uuc8 on 2026-12-20")
    ok(latest15["entries"][-1]["id"] == "I1Ed_hB3hHE", "YouTube RSS oldest sampled entry = I1Ed_hB3hHE")

    # ------------------------------------------------------- data: Douyin / XHS
    dy = load("douyin_dated32.json")
    ok(dy["count"] == len(dy["videos"]) == 32, "Douyin dated sample = 32 (not full 1,410)")
    slog = load("douyin_slogans121.json")
    ok(slog["count"] == len(slog["slogans"]) == 121, "Douyin slogan sample = 121")
    xhs = load("xiaohongshu_dated51.json")
    ok(len(xhs["aug_plus"]) == 17 and len(xhs["earlier"]) == 34, "Xiaohongshu dated archive = 17 recent + 34 earlier = 51")
    xlive = load("xiaohongshu_live32.json")
    ok(xlive["count"] == len(xlive["notes"]) == 32, "Xiaohongshu live sample = 32 cards")
    ok("1,410" in skill and "不是全量" in skill, "SKILL marks Douyin 1,410 as total-but-not-collected vs sample")

    # ------------------------------------------------------ docs / consistency
    print("\n[8] 文档与数据口径一致")
    for needle in ["alan-shao-perspective", "YMB923/alan-shao-skill", "1.4.0", "3,202", "805", "86", "492", "2026-12-29", "非本人"]:
        ok(needle in readme or needle in skill, f"README/SKILL states: {needle}")
    for needle in ["邵艾伦.skill", "张雪峰", "女娲", "1.4.0", "3,202", "805", "492", "回答硬规则", "6–10"]:
        ok(needle in readme, f"README includes: {needle}")
    ok("邵艾伦.skill" in readme and "不是语录合集" in readme, "README leads with the skill identity and claim")
    ok(readme.count("张雪峰") >= 1 and "口吻" in readme, "README clarifies packaging inspiration vs 邵艾伦 voice")
    ok("oh-my-skills" not in readme and "shao-ailun-perspective-v2" not in readme, "README has no stale repo/install name")
    ok("v1.0.0 — 2026-12-26" in changelog and "3,114" in changelog and "805" in changelog and "1.0.0" in changelog, "CHANGELOG records v1.0.0 facts")
    ok("v1.0.1 — 2026-12-26" in changelog and "回链" in changelog, "CHANGELOG records the v1.0.1 citation pass")
    ok("v1.1.0 — 2026-12-26" in changelog and "回答硬规则" in changelog and "answer_check.py" in changelog,
       "CHANGELOG records the v1.1.0 answer-quality pass")
    ok("v1.2.0 — 2026-12-26" in changelog and "自然锚点" in changelog and "pointer_links" in changelog,
       "CHANGELOG records the v1.2.0 natural-anchor fix")
    ok("v1.3.0 — 2026-12-29" in changelog and "3,155" in changelog and "41" in changelog,
       "CHANGELOG records the v1.3.0 2026-12-29 refresh")
    ok("v1.4.0 — 2026-12-29" in changelog and "3,202" in changelog and "47" in changelog and "4,606" in changelog,
       "CHANGELOG records the v1.4.0 evening gap-fill and honest limits")
    ok("早期内部底稿" in changelog, "CHANGELOG explains restart from 1.0.0")
    for needle in ["maxiaochaos", "nuwa-skill", "zhangxuefeng-skill", "big-wolf-1/shao-ailun-perspective", "YMB923"]:
        ok(needle in credits, f"CREDITS names: {needle}")
    for needle in ["MIT", "maxiaochaos", "alan-shao-skill"]:
        ok(needle in read("THIRD_PARTY_NOTICES.md"), f"THIRD_PARTY_NOTICES includes: {needle}")
    ok("Copyright (c) 2026 YMB923" in read("LICENSE"), "LICENSE carries YMB923 copyright")
    for needle in ["805", "679", "126", "86", "3,202", "4,606", "1,575", "47", "2026-02-27", "3,192", "492", "BV19QUHzoEzw", "BV1fcHD6cEw3", "BV1kq4y187Gy", "234,865", "46,751"]:
        ok(needle in catalog, f"works-catalog includes checked fact: {needle}")
    for needle in ["805", "679", "126", "86", "341", "364", "BV19QUHzoEzw", "BV1H3411b7zJ", "2026-12-29", "120.2"]:
        ok(needle in archive, f"bilibili-archive includes checked fact: {needle}")
    ok(catalog.count("BV19QUHzoEzw") + archive.count("BV19QUHzoEzw") >= 2, "latest Bilibili work is linked in catalog and archive")
    for needle in ["https://github.com/maxiaochaos/alan-shao-skill", "https://github.com/alchaincyf/nuwa-skill", "https://github.com/alchaincyf/zhangxuefeng-skill"]:
        ok(needle in sources and needle in credits, f"third-party attribution URL present: {needle}")

    print("\n[9] 旧身份、路径与安全")
    banned = ["shao-ailun-perspective-v2", "v3.0.0", "v2.0.0", "oh-my-skills", "2.0.0 —", "3.0.0 —"]
    text_files = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix in {".md", ".py"}]
    for rel in ["SKILL.md", "README.md", "CHANGELOG.md", "references/works-catalog.md", "references/bilibili-archive.md", "examples/demo-conversations.md", "CREDITS.md"]:
        chunk = read(rel)
        for bad in banned:
            ok(bad not in chunk, f"{rel}: no stale identity token {bad!r}")
    local_path_re = re.compile(r"(?:[A-Za-z]:\\" + "Users\\" + "|/" + "Users/" + "|/" + "home/" + "|C:/" + "Users/)")
    for p in text_files:
        rel = p.relative_to(ROOT).as_posix()
        chunk = p.read_text(encoding="utf-8-sig", errors="replace")
        ok(not local_path_re.search(chunk), f"no machine-local absolute path in {rel}")
    secrets = ["SESSDATA=", "web_session=", "cookie=", "api_key="]
    for rel in ["references/sources.md", "SKILL.md", "README.md", "references/works-catalog.md", "references/bilibili-archive.md"]:
        chunk = read(rel)
        for bad in secrets:
            ok(bad.lower() not in chunk.lower(), f"{rel}: no credential-like literal {bad!r}")

    # ----------------------------------------------------------------- summary
    total = len(RESULTS)
    failed = total - sum(RESULTS)
    print(f"\n{'=' * 52}\n{total - failed}/{total} checks passed" + (f"; {failed} FAILED" if failed else " — ALL GREEN"))
    print("Package: alan-shao-perspective (v1.4.0, data anchor 2026-12-29; X gap-filled, Bilibili/YouTube refreshed, Douyin/XHS 2026-12-26)")
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main())
