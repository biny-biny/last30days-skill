import unittest

from lib import entertainment, schema


def item(title: str, body: str = "", snippet: str = "", why_relevant: str = "") -> schema.SourceItem:
    return schema.SourceItem(
        item_id=title,
        source="reddit",
        title=title,
        body=body,
        url=f"https://example.com/{title.replace(' ', '-').lower()}",
        snippet=snippet,
        why_relevant=why_relevant,
    )


class IsEntertainmentRelevantTests(unittest.TestCase):
    def test_keeps_item_with_entertainment_context(self):
        it = item("선재 업고 튀어 시청률 대박", body="드라마 종영 반응")
        self.assertTrue(entertainment.is_entertainment_relevant(it, source="grounding"))

    def test_drops_exclusion_only_item_on_grounding(self):
        it = item("Actor announces new real estate investment", body="stock ipo merger")
        self.assertFalse(entertainment.is_entertainment_relevant(it, source="grounding"))

    def test_drops_exclusion_only_item_even_on_community_source(self):
        it = item("Actor sues former agency over stock deal", body="lawsuit investment")
        self.assertFalse(entertainment.is_entertainment_relevant(it, source="reddit"))

    def test_keeps_ambiguous_item_on_community_source(self):
        it = item("omg episode 9 destroyed me", body="")
        self.assertTrue(entertainment.is_entertainment_relevant(it, source="reddit"))
        self.assertTrue(entertainment.is_entertainment_relevant(it, source="x"))

    def test_drops_ambiguous_item_on_grounding(self):
        it = item("Kim Soo-hyun update", body="")
        self.assertFalse(entertainment.is_entertainment_relevant(it, source="grounding"))

    def test_context_keyword_beats_exclusion_when_both_present(self):
        it = item("Actor's drama review amid lawsuit reports", body="")
        self.assertTrue(entertainment.is_entertainment_relevant(it, source="grounding"))


class EvaluateVerdictTests(unittest.TestCase):
    def test_verdict_reports_matched_context_keywords(self):
        it = item("선재 업고 튀어 시청률 대박", body="드라마 종영 반응")
        verdict = entertainment.evaluate(it, source="grounding")
        self.assertTrue(verdict.keep)
        self.assertIn("시청률", verdict.matched_context)
        self.assertIn("드라마", verdict.matched_context)
        self.assertEqual(frozenset(), verdict.matched_exclusion)

    def test_verdict_reports_matched_exclusion_keywords(self):
        it = item("Actor announces new real estate investment", body="stock ipo merger")
        verdict = entertainment.evaluate(it, source="grounding")
        self.assertFalse(verdict.keep)
        self.assertIn("investment", verdict.matched_exclusion)
        self.assertIn("real estate", verdict.matched_exclusion)
        self.assertEqual(frozenset(), verdict.matched_context)


if __name__ == "__main__":
    unittest.main()
