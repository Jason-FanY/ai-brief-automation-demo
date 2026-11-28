import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import brief_generator as bg  # noqa: E402


class BriefGeneratorTest(unittest.TestCase):
    def setUp(self):
        self.articles = bg.load_articles(ROOT / "data" / "sample_feeds.json")

    def test_load_articles(self):
        self.assertGreaterEqual(len(self.articles), 7)
        self.assertTrue(all(article.title for article in self.articles))

    def test_dedupe(self):
        deduped = bg.dedupe(self.articles)
        urls = [article.url for article in deduped]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertEqual(len(deduped), len(self.articles) - 1)

    def test_filter_by_keywords(self):
        terms = bg.keywords_to_terms(["n8n"])
        matched = bg.filter_articles(self.articles, terms, 10)
        self.assertTrue(matched)
        self.assertTrue(all("n8n" in (a.title + a.content).lower() for a in matched))

    def test_summarize_uses_source_text(self):
        terms = bg.keywords_to_terms(["自动化"])
        summary = bg.summarize(self.articles[0].content, terms)
        self.assertTrue(summary)
        self.assertIn("自动化", summary)

    def test_render_markdown_and_html(self):
        terms = bg.keywords_to_terms(["AI"])
        selected = bg.filter_articles(self.articles, terms, 3)
        markdown = bg.render_markdown(selected, terms, "2026-11-29 00:00 CST", ["AI"])
        html_output = bg.render_html(markdown)
        self.assertIn("# AI 自动化简报", markdown)
        self.assertIn("> 关键词：AI", markdown)
        self.assertIn("**可行动点**：围绕“AI”", markdown)
        self.assertIn("<h1>AI 自动化简报</h1>", html_output)
        self.assertIn("<html lang='zh-CN'>", html_output)


if __name__ == "__main__":
    unittest.main()
