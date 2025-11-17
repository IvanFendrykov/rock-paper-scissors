import unittest

from game.score import PlayerRecord, GameRecord
from game.settings import MAX_RECORDS_NUMBER, MODE_NORMAL, MODE_HARD


class TestPlayerRecord(unittest.TestCase):

    def test_gt_compares_by_score(self):
        # r1 must be bigger result than r2
        r1 = PlayerRecord("Van", MODE_NORMAL, 10)
        r2 = PlayerRecord("Van", MODE_NORMAL, 5)

        self.assertTrue(r1 > r2)
        self.assertFalse(r2 > r1)

    def test_str_contains_basic_info(self):
        # check that string has name, mode and score
        r = PlayerRecord("Van", MODE_NORMAL, 15)
        s = str(r)

        self.assertIn("Van", s)
        self.assertIn(MODE_NORMAL, s)
        self.assertIn("15", s)


class TestGameRecord(unittest.TestCase):

    def test_add_record_new_player(self):
        # new player should be added to list
        gr = GameRecord()
        record = PlayerRecord("Van", MODE_NORMAL, 10)

        gr.add_record(record)

        self.assertEqual(len(gr.records), 1)
        self.assertIs(gr.records[0], record)

    def test_add_record_same_player_lower_results(self):
        # try to add smaller result for the same player
        gr = GameRecord()

        r1 = PlayerRecord("Van", MODE_NORMAL, 10)
        gr.add_record(r1)

        r2 = PlayerRecord("Van", MODE_NORMAL, 5)
        gr.add_record(r2)

        # record should not change
        self.assertEqual(len(gr.records), 1)
        self.assertIs(gr.records[0], r1)
        self.assertEqual(gr.records[0].score, 10)

    def test_add_record_same_player_higher_results(self):
        # try to add better result for the same player
        gr = GameRecord()

        r1 = PlayerRecord("Van", MODE_NORMAL, 10)
        gr.add_record(r1)

        r2 = PlayerRecord("Van", MODE_NORMAL, 20)
        gr.add_record(r2)

        # now record must be updated
        self.assertEqual(len(gr.records), 1)
        self.assertIs(gr.records[0], r2)
        self.assertEqual(gr.records[0].score, 20)

    def test_add_record_different_mode(self):
        # same name but different mode -> two records
        gr = GameRecord()

        r1 = PlayerRecord("Van", MODE_NORMAL, 10)
        r2 = PlayerRecord("Van", MODE_HARD, 15)

        gr.add_record(r1)
        gr.add_record(r2)

        self.assertEqual(len(gr.records), 2)
        modes = {rec.mode for rec in gr.records}
        self.assertEqual(modes, {MODE_NORMAL, MODE_HARD})

    def test_prepare_records(self):
        # try to add too many results to list
        gr = GameRecord()

        for i in range(MAX_RECORDS_NUMBER + 3):
            rec = PlayerRecord(f"Player{i}", MODE_NORMAL, i)
            gr.add_record(rec)

        gr.prepare_records()

        # list size should not be bigger than MAX_RECORDS_NUMBER
        self.assertEqual(len(gr.records), MAX_RECORDS_NUMBER)

        # first score should be >= last score (sorted desc)
        first_score = gr.records[0].score
        last_score = gr.records[-1].score
        self.assertGreaterEqual(first_score, last_score)


if __name__ == "__main__":
    unittest.main()
