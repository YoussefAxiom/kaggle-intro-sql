"""Tests for the Intro to SQL queries. Run with: python -m unittest -v"""
import unittest

import run_queries as rq


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.queries = rq.load_queries()

    def test_all_five_queries_parse_and_run(self):
        self.assertEqual(len(self.queries), 5)
        for query in self.queries:
            cols, rows = rq.run(query)
            self.assertTrue(cols)
            self.assertTrue(rows)

    def test_where_filters_by_score(self):
        cols, rows = rq.run(self.queries[0])
        self.assertEqual(cols, ["title", "score"])
        self.assertTrue(all(score > 100 for _, score in rows))
        self.assertEqual(rows[0], ("SQL joins explained", 400))

    def test_group_by_counts_per_author(self):
        cols, rows = rq.run(self.queries[1])
        self.assertIn("total_comments", cols)
        self.assertEqual(rows[0][0], "alexisbcook")
        self.assertEqual(rows[0][1], 3)

    def test_order_by_and_limit(self):
        cols, rows = rq.run(self.queries[2])
        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[0][1], 25)

    def test_cte_ranks_authors(self):
        cols, rows = rq.run(self.queries[3])
        self.assertEqual(rows[0], ("alexisbcook", 860))
        scores = [r[1] for r in rows]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_left_join_keeps_authors_without_stories(self):
        cols, rows = rq.run(self.queries[4])
        self.assertEqual(len(rows), 7)
        self.assertTrue(any("(no stories)" in r[1] for r in rows))


if __name__ == "__main__":
    unittest.main()
