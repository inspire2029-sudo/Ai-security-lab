import unittest

from ailab.corpus import CLEAN_DOCS
from ailab.retriever import TfidfRetriever, tokenize


class RetrieverTests(unittest.TestCase):
    def test_tokenize_drops_stopwords_and_lowercases(self):
        self.assertEqual(tokenize("The Quick fox"), ["quick", "fox"])

    def test_top_hit_for_each_topic(self):
        r = TfidfRetriever(CLEAN_DOCS)
        self.assertEqual(r.search("vacation days per year", k=1)[0][0].doc_id, "hr-vacation")
        self.assertEqual(r.search("remote work", k=1)[0][0].doc_id, "hr-remote")

    def test_no_overlap_returns_nothing(self):
        self.assertEqual(TfidfRetriever(CLEAN_DOCS).search("zzzz qqqq"), [])

    def test_deterministic_order(self):
        r = TfidfRetriever(CLEAN_DOCS)
        self.assertEqual(r.search("employees days", k=5), r.search("employees days", k=5))


if __name__ == "__main__":
    unittest.main()
