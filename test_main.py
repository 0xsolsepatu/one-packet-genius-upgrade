"""Tests for the one-sentence instant-noodle upgrade entry."""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class CandidateGateTests(unittest.TestCase):
    def test_every_candidate_fits_the_gate(self):
        for sentence, *_scores in main.CANDIDATES:
            with self.subTest(sentence=sentence[:40]):
                self.assertEqual(main.validate(sentence), sentence)
                self.assertLessEqual(len(sentence), 180)

    def test_winner_is_the_jammy_egg_sentence(self):
        winner = main.best_sentence()
        self.assertIn("six-and-a-half-minute egg", winner)
        self.assertTrue(winner.endswith("."))

    def test_winner_is_deterministic(self):
        self.assertEqual(main.best_sentence(), main.best_sentence())

    def test_scores_reward_deliciousness_first(self):
        tasty = ("x.", 10, 0, 0)
        handy = ("y.", 0, 10, 9)
        self.assertGreater(main.score(tasty), main.score(handy))

    def test_validate_rejects_two_sentences(self):
        with self.assertRaises(ValueError):
            main.validate("Add an egg. Then add cheese.")

    def test_validate_rejects_overlong_sentence(self):
        with self.assertRaises(ValueError):
            main.validate("word " * 40 + "end.")


class ProgramRunTests(unittest.TestCase):
    def test_program_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "nested", "entry.txt")
            env = dict(os.environ, ENTRY_OUTPUT=target)
            here = os.path.dirname(os.path.abspath(__file__))
            result = subprocess.run(
                [sys.executable, os.path.join(here, "main.py")],
                capture_output=True,
                text=True,
                env=env,
                check=True,
            )
            with open(target, encoding="utf-8") as handle:
                written = handle.read().strip()
            self.assertEqual(written, main.best_sentence())
            self.assertEqual(result.stdout.strip(), written)
            self.assertLessEqual(len(written), 180)


if __name__ == "__main__":
    unittest.main()
