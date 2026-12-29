#!/usr/bin/env python3
"""回答草稿自检：像邵艾伦地说话，同时做到句句有据、链接可核。

用法：
    python -X utf8 scripts/answer_check.py draft.md
    python -X utf8 scripts/answer_check.py examples/demo-conversations.md
    python -X utf8 scripts/answer_check.py draft.md --min-links 8

这个脚本做四件事：
1. 找出“实质句”，要求每个实质句内部就近带 Markdown 链接；
2. 检查锚点是否为自然短语：出现「原帖」「原片」「原话」「来源」「这里」等可见标签直接 FAIL；
3. 检查链接数量（实质句 >=4 时默认至少 6 个不同 URL，1–3 句至少 3 个）；
4. 对 X 原帖 ID、B 站 BV 号、YouTube 视频 ID 做随包快照比对。

它不是事实核查器：格式与快照通过，只说明“有可点的出处且 ID 真实存在”，
链接是否真的支撑这句话，仍要发布者点开读一遍。无法离线核验的外链会单独列出。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "references" / "data"

MIN_SUBSTANTIVE_CHARS = 12

LINK_RE = re.compile(r"\[([^\]\n]+)\]\((https?://[^)\s]+)\)")
TOKEN_RE = re.compile("\ue000(\\d+)\ue001")
SENTENCE_SPLIT_RE = re.compile(r"[。！？!?]+|\n+")
CODE_FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
SKIP_LINE_PREFIXES = (
    "#", "---", "***", "*用到", "*来源", "*边界", "*校验", "*声明",
    "**以下全部", "**用户**", "**问**", "> **以下全部",
)

X_STATUS_RE = re.compile(r"^https?://(?:www\.|mobile\.)?(?:x|twitter)\.com/AlanShao111/status/(\d+)", re.I)
X_OTHER_RE = re.compile(r"^https?://(?:www\.|mobile\.)?(?:x|twitter)\.com/[^/]+/status/(\d+)", re.I)
BV_RE = re.compile(r"^https?://(?:www\.|m\.)?bilibili\.com/video/(BV[0-9A-Za-z]+)", re.I)
YT_WATCH_RE = re.compile(r"^https?://(?:www\.|m\.)?youtube\.com/(?:watch\?(?:[^#]*&)?v=|shorts/|live/|embed/)([\w-]{11})", re.I)
YT_SHORT_RE = re.compile(r"^https?://youtu\.be/([\w-]{11})", re.I)

EXEMPT_PATTERNS = tuple(re.compile(p) for p in (
    r"不是邵艾伦本人",
    r"不是本人发言",
    r"不是本人原话",
    r"非本人原话",
    r"不构成(?:投资|医疗|法律|心理)建议",
    r"^按公开资料",
    r"^以上(?:全部)?(?:是|为)?仿写",
    r"^编写者",
    r"^注[：:]",
    r"^（?注[：:]",
))

BOILERPLATE = (
    "希望对你有帮助", "希望对你有所帮助", "作为AI", "作为一个AI", "综上所述",
    "总而言之", "首先，", "其次，", "值得注意的是", "让我们一起",
    "在这个快节奏的时代", "赋能", "底层逻辑", "闭环",
)

# 回答里只允许用正文的自然短语当锚点；这些「指针式」锚点像 bug，直接判 FAIL。
POINTER_ANCHOR_RE = re.compile(
    r"原帖|原片|原话|原文|这里|这儿|点这|看这|戳这|点击|详见|出处|来源|"
    r"参考链接|参考资料|相关链接|原文链接|^参考$|^链接$|^证据$|^依据$|"
    r"^(?:这|那)(?:条|篇|个|句)?(?:帖子|视频|推文|文章)?$|^(?:这条|这个|这句)$"
)


def _is_pointer_anchor(anchor: str) -> bool:
    """锚点是否是「原帖」「这里」「来源」这类可见指针标签，而不是正文短语。"""
    plain = re.sub(r"[\s\u3000「」『』《》【】()（）\[\]\"'“”‘’·.,，。:：;；!！?？~—\-]+", "", anchor)
    if not plain:
        return True
    return bool(POINTER_ANCHOR_RE.search(plain))


def _load_json(name: str) -> Any:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


_CACHE: dict[str, set[str]] | None = None


def snapshot_ids() -> dict[str, set[str]]:
    global _CACHE
    if _CACHE is not None:
        return _CACHE
    x_posts = _load_json("x_posts_2026-07-26_12-29.json").get("posts", [])
    yt = _load_json("youtube_videos_492.json").get("videos", [])
    yt_extra = _load_json("youtube_latest15.json").get("entries", [])
    bv = [v.get("bvid") for v in _load_json("bilibili_videos_805.json").get("videos", []) if v.get("bvid")]
    _CACHE = {
        "x": {str(p.get("id")) for p in x_posts if p.get("id")},
        "bv": set(bv),
        "yt": {v.get("id") for v in yt if v.get("id")} | {v.get("id") for v in yt_extra if v.get("id")},
    }
    return _CACHE


def _canonical_url(url: str) -> str:
    """合并同一原帖/原片的书写变体，链接去重时使用。"""
    m = X_STATUS_RE.match(url)
    if m:
        return f"https://x.com/AlanShao111/status/{m.group(1)}"
    m = BV_RE.match(url)
    if m:
        return f"https://www.bilibili.com/video/{m.group(1)}"
    for rx in (YT_WATCH_RE, YT_SHORT_RE):
        m = rx.match(url)
        if m:
            return f"https://www.youtube.com/watch?v={m.group(1)}"
    return url.split("#", 1)[0].split("?", 1)[0].rstrip("/")


def _classify_url(url: str) -> tuple[str, str, str | None]:
    """返回 (kind, canonical, invalid_reason)。"""
    ids = snapshot_ids()
    m = X_STATUS_RE.match(url)
    if m:
        ok = m.group(1) in ids["x"]
        return "x", _canonical_url(url), None if ok else f"X 帖子 {m.group(1)} 不在随包快照"
    if X_OTHER_RE.match(url):
        return "x_other", _canonical_url(url), None
    m = BV_RE.match(url)
    if m:
        ok = m.group(1) in ids["bv"]
        return "bilibili", _canonical_url(url), None if ok else f"B 站视频 {m.group(1)} 不在随包快照"
    for rx in (YT_WATCH_RE, YT_SHORT_RE):
        m = rx.match(url)
        if m:
            ok = m.group(1) in ids["yt"]
            return "youtube", _canonical_url(url), None if ok else f"YouTube 视频 {m.group(1)} 不在随包快照"
    return "external", _canonical_url(url), None


def _plain(masked: str, links: list[dict[str, str]] | None = None) -> str:
    if links is None:
        text = TOKEN_RE.sub("", masked)
    else:
        text = TOKEN_RE.sub(lambda m: links[int(m.group(1))]["anchor"], masked)
    text = re.sub(r"\*\*|__|~~", "", text)
    return text.strip()


def _char_count(masked: str, links: list[dict[str, str]] | None = None) -> int:
    plain = _plain(masked, links)
    return len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", plain))


def _is_exempt(plain: str, chars: int) -> bool:
    # 只豁免单独的免责声明/边界声明；不能靠给整段观点句加“不是本人原话”来绕过。
    return chars <= 40 and any(rx.search(plain) for rx in EXEMPT_PATTERNS)


def extract_sentences(text: str) -> list[dict[str, Any]]:
    """把回答拆成句子，并把每个句内 Markdown 链接映射回句子。"""
    cleaned = CODE_FENCE_RE.sub("\n", text)
    cleaned = re.sub(r"<!--.*?-->", "", cleaned, flags=re.S)
    cleaned = INLINE_CODE_RE.sub(" ", cleaned)
    out: list[dict[str, Any]] = []
    for raw in cleaned.splitlines():
        line = raw.strip()
        if not line or line.startswith(SKIP_LINE_PREFIXES):
            continue
        if re.fullmatch(r"[|\s:\-]+", line):  # 表格分隔行
            continue
        line = re.sub(r"^>\s*", "", line)
        line = re.sub(r"^\*\*邵艾伦\.skill\*\*\s*[：:]\s*", "", line)
        line = re.sub(r"^(?:[-*+]|\d+[.)、])\s+", "", line)
        links: list[dict[str, str]] = []

        def repl(m: re.Match[str]) -> str:
            idx = len(links)
            url = m.group(2)
            kind, canonical, bad = _classify_url(url)
            links.append({"anchor": m.group(1), "url": url, "kind": kind,
                          "canonical": canonical, "invalid": bad or ""})
            # 只保留占位符：锚文本里若有问号/感叹号，不能把句子从这里切开。
            return f"\ue000{idx}\ue001"

        masked_line = LINK_RE.sub(repl, line)
        for piece in SENTENCE_SPLIT_RE.split(masked_line):
            indices = [int(i) for i in TOKEN_RE.findall(piece)]
            piece_links = [links[i] for i in indices]
            plain = _plain(piece, links)
            chars = _char_count(piece, links)
            if not plain and not piece_links:
                continue
            exempt = _is_exempt(plain, chars)
            substantive = (not exempt) and chars >= MIN_SUBSTANTIVE_CHARS
            out.append({
                "masked": piece.strip(),
                "text": plain,
                "chars": chars,
                "links": piece_links,
                "exempt": exempt,
                "substantive": substantive,
            })
    return out


def min_links_for(substantive_count: int) -> int:
    if substantive_count >= 4:
        return 6
    if substantive_count >= 1:
        return 3
    return 0


def analyze_text(text: str, min_links: int | None = None) -> dict[str, Any]:
    sentences = extract_sentences(text)
    substantive = [s for s in sentences if s["substantive"]]
    uncited = [s for s in substantive if not s["links"]]
    all_links = [l for s in sentences for l in s["links"]]
    pointer_links = [l for l in all_links if _is_pointer_anchor(l["anchor"])]
    unique: dict[str, dict[str, str]] = {}
    for link in all_links:
        unique.setdefault(link["canonical"], link)
    invalid = [l for l in unique.values() if l["invalid"]]
    kinds: dict[str, int] = {}
    for link in unique.values():
        kinds[link["kind"]] = kinds.get(link["kind"], 0) + 1
    need = min_links_for(len(substantive)) if min_links is None else min_links
    warnings = [p for p in BOILERPLATE if p in text]
    ok = (not uncited) and len(unique) >= need and (not invalid) and (not pointer_links)
    coverage = 1.0 if not substantive else (len(substantive) - len(uncited)) / len(substantive)
    return {
        "ok": ok,
        "sentences": sentences,
        "substantive_count": len(substantive),
        "uncited": uncited,
        "unique_links": list(unique.values()),
        "invalid": invalid,
        "pointer_links": pointer_links,
        "link_kinds": kinds,
        "min_links": need,
        "coverage": coverage,
        "warnings": warnings,
    }


def _preview(text: str, limit: int = 72) -> str:
    return text if len(text) <= limit else text[:limit] + "…"


def report(name: str, result: dict[str, Any]) -> None:
    sub = result["substantive_count"]
    cov = result["coverage"] * 100
    print(f"\nanswer_check — {name}")
    print(f"[1] 实质句（去链接后 >= {MIN_SUBSTANTIVE_CHARS} 字，免责声明与短语气句除外）: {sub} 句")
    print(f"[2] 句句有据: {'PASS' if not result['uncited'] else 'FAIL'}"
          f"  覆盖率 {cov:.0f}% ({sub - len(result['uncited'])}/{sub})")
    for s in result["uncited"]:
        print(f"    - 缺依据: 「{_preview(s['text'])}」")
    links = result["unique_links"]
    print(f"[3] 就近 Markdown 链接（去重）: {len(links)} 个，要求 >= {result['min_links']} 个 "
          f"{'PASS' if len(links) >= result['min_links'] else 'FAIL'}")
    kinds = result["link_kinds"]
    if links:
        print("    分类: " + "，".join(f"{k}={v}" for k, v in sorted(kinds.items())))
    for l in result["invalid"]:
        print(f"    - 快照未命中: {l['invalid']}  [{l['url']}]")
    print(f"[4] 自然锚点（不能是原帖/原片/原话/来源/这里等标签）: "
          f"{'PASS' if not result['pointer_links'] else 'FAIL'}")
    for l in result["pointer_links"]:
        print(f"    - 标签式锚点: 「{l['anchor']}」  →  {l['url']}（把锚文本换成正文里的自然短语）")
    external = [l for l in links if l["kind"] in ("external", "x_other")]
    if external:
        print(f"    提示: {len(external)} 个外链未离线核验，发布前请打开确认能支撑对应句：")
        for l in external:
            print(f"      · {l['url']}")
    if result["warnings"]:
        print("[5] 口吻提示（WARN，不阻断）: 出现客服/公文腔词：" + "、".join(result["warnings"]))
    else:
        print("[5] 口吻提示: 未发现客服/公文腔高频词（最终仍需人判断像不像邵艾伦）")
    print("结果: " + ("PASS — 可发布前的人工终检" if result["ok"] else "FAIL — 补齐依据/链接或改自然锚点后再发"))
    print("注意: 本检查只验证格式、链接密度与快照 ID；链接是否语义上支持这句话，发布前仍需点开逐句核对。")


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    parser = argparse.ArgumentParser(description="邵艾伦.skill 回答草稿自检：句句有据 + 口吻提示")
    parser.add_argument("draft", nargs="?", default="-", help="回答草稿 .md 路径；- 表示从标准输入读取")
    parser.add_argument("--min-links", type=int, default=None, help="覆盖自动阈值（默认：实质句>=4 需 6 个，1–3 句需 3 个）")
    args = parser.parse_args(argv)
    if args.draft == "-":
        text = sys.stdin.read()
        name = "<stdin>"
    else:
        path = Path(args.draft)
        if not path.is_file():
            print(f"找不到草稿：{path}", file=sys.stderr)
            return 2
        text = path.read_text(encoding="utf-8-sig")
        name = str(path)
    result = analyze_text(text, args.min_links)
    report(name, result)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
