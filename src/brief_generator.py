#!/usr/bin/env python3
"""Generate a Markdown/HTML briefing from a JSON feed file.

Standard library only. Designed as a portfolio demo for an AI automation
freelance service: input -> cleanup -> keyword scoring -> summary -> delivery.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

SENTENCE_SPLIT = re.compile(r"(?<=[。！？!?\.])\s+")


@dataclass
class Article:
    title: str
    url: str
    content: str
    published: str = ""
    source: str = "未标明来源"


def load_articles(path: str | Path) -> list[Article]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(raw, dict):
        raw = raw.get("articles", [])
    if not isinstance(raw, list):
        raise ValueError("Feed JSON must be a list or {'articles': [...]}")

    articles: list[Article] = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or "").strip()
        content = str(item.get("content") or item.get("summary") or "").strip()
        if not title or not content:
            continue
        articles.append(
            Article(
                title=title,
                url=str(item.get("url") or "").strip(),
                content=content,
                published=str(item.get("published") or "").strip(),
                source=str(item.get("source") or "未标明来源").strip(),
            )
        )
    return articles


def keywords_to_terms(keywords: Iterable[str]) -> list[str]:
    terms: list[str] = []
    for keyword in keywords:
        keyword = keyword.strip().lower()
        if not keyword:
            continue
        terms.append(keyword)
        terms.extend(re.findall(r"[a-z0-9]+", keyword))
    return list(dict.fromkeys(terms))


def dedupe(articles: Iterable[Article]) -> list[Article]:
    seen: set[str] = set()
    output: list[Article] = []
    for article in articles:
        key = (article.url or article.title).lower()
        if key in seen:
            continue
        seen.add(key)
        output.append(article)
    return output


def split_sentences(text: str) -> list[str]:
    parts = [part.strip() for part in SENTENCE_SPLIT.split(text) if part.strip()]
    return parts or ([text.strip()] if text.strip() else [])


def score_sentence(sentence: str, terms: list[str]) -> float:
    lowered = sentence.lower()
    score = sum(3.0 for term in terms if term and term in lowered)
    score += min(len(sentence), 220) / 220
    return score


def summarize(text: str, terms: list[str], max_sentences: int = 2) -> str:
    sentences = split_sentences(text)
    if not sentences:
        return "（无正文摘要）"
    ranked = sorted(
        ((score_sentence(sentence, terms), index, sentence) for index, sentence in enumerate(sentences)),
        key=lambda row: (-row[0], row[1]),
    )
    chosen = sorted(ranked[:max_sentences], key=lambda row: row[1])
    return " ".join(row[2] for row in chosen)


def filter_articles(articles: Iterable[Article], terms: list[str], limit: int) -> list[Article]:
    matched = []
    for article in articles:
        haystack = f"{article.title} {article.content}".lower()
        if not terms or any(term in haystack for term in terms):
            matched.append(article)
    return matched[:max(limit, 0)]


def action_point(article: Article, terms: list[str], labels: list[str] | None = None) -> str:
    haystack = f"{article.title} {article.content}".lower()
    labels = labels or terms
    focus = "该主题"
    for term in terms:
        if term and term in haystack:
            focus = next((label for label in labels if label.lower() == term), term)
            break
    return (
        f"**可行动点**：围绕“{focus}”定义一个可重复流程：写清输入、筛选规则和输出格式，"
        "先做 1 页样例再扩展。"
    )


def render_markdown(
    articles: list[Article],
    terms: list[str],
    generated_at: str,
    display_keywords: list[str] | None = None,
) -> str:
    shown = display_keywords if display_keywords is not None else terms
    lines = [
        "# AI 自动化简报",
        "",
        f"> 生成时间：{generated_at}",
        "",
        f"> 关键词：{', '.join(shown) if shown else '全部'}",
        "",
    ]
    if not articles:
        lines += ["本次没有匹配的更新。", ""]
        return "\n".join(lines)

    for index, article in enumerate(articles, start=1):
        lines += [f"## {index}. {article.title}", "", f"- 来源：{article.source}"]
        if article.published:
            lines += [f"- 发布时间：{article.published}"]
        if article.url:
            lines += [f"- 链接：{article.url}"]
        lines += [
            "",
            f"**摘要**：{summarize(article.content, terms)}",
            "",
            action_point(article, terms, shown),
            "",
        ]
    lines += ["---", "", "_本简报由脚本自动生成，示例数据仅用于作品集演示。_", ""]
    return "\n".join(lines)


def render_html(markdown: str) -> str:
    body: list[str] = []
    for line in markdown.splitlines():
        if line.startswith("# "):
            body.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.startswith("## "):
            body.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.startswith("> "):
            body.append(f"<blockquote>{html.escape(line[2:])}</blockquote>")
        elif line.strip() == "---":
            body.append("<hr>")
        elif line.startswith("**摘要**："):
            body.append(f"<p><strong>摘要</strong>：{html.escape(line[len('**摘要**：'):])}</p>")
        elif line.startswith("**可行动点**："):
            body.append(f"<p><strong>可行动点</strong>：{html.escape(line[len('**可行动点**：'):])}</p>")
        elif line.startswith("- "):
            body.append(f"<li>{html.escape(line[2:])}</li>")
        elif line.strip() and not line.startswith("_本简报由脚本自动生成"):
            body.append(f"<p>{html.escape(line)}</p>")

    css = (
        "body{font-family:system-ui,-apple-system,'Microsoft YaHei',sans-serif;"
        "max-width:820px;margin:40px auto;line-height:1.7;color:#1f2937}"
        "h1,h2{color:#111827}blockquote{color:#6b7280;border-left:3px solid #d1d5db;"
        "padding-left:12px}hr{border:0;border-top:1px solid #e5e7eb;margin:24px 0}"
    )
    return (
        "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        "<title>AI 自动化简报</title><style>" + css + "</style></head><body>"
        + "".join(body)
        + "</body></html>"
    )


def write_text(path: str | Path, content: str) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a Markdown/HTML brief from JSON feeds.")
    parser.add_argument("--feeds", required=True, help="Path to feed JSON file")
    parser.add_argument("--output", required=True, help="Markdown output path")
    parser.add_argument("--html-output", help="Optional HTML output path")
    parser.add_argument("--keywords", nargs="*", default=[], help="Keywords for filtering and scoring")
    parser.add_argument("--limit", type=int, default=5, help="Maximum number of items")
    args = parser.parse_args()

    articles = dedupe(load_articles(args.feeds))
    terms = keywords_to_terms(args.keywords)
    selected = filter_articles(articles, terms, args.limit)
    generated_at = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M %Z")
    markdown = render_markdown(selected, terms, generated_at, args.keywords)

    markdown_path = write_text(args.output, markdown)
    print(f"Wrote {markdown_path} with {len(selected)} item(s)")
    if args.html_output:
        html_path = write_text(args.html_output, render_html(markdown))
        print(f"Wrote {html_path}")


if __name__ == "__main__":
    main()
