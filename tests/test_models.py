import sys
import os
import uuid
import unittest
import tempfile

import database.database as db_module
_tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
db_module.DB_PATH = _tmp.name
_tmp.close()

from database.database import init_db
from models.user import User
from models.profile import Profile
from models.challenge import Challenge
from managers.score_manager import ScoreManager

init_db()


def _uid():
    return uuid.uuid4().hex[:8]


class TestUserAuth(unittest.TestCase):
    def test_register_and_login(self):
        u = _uid()
        user = User.register(f"u_{u}", f"{u}@x.com", "pass")
        self.assertEqual(user.username, f"u_{u}")

    def test_login_success(self):
        u = _uid()
        User.register(f"u_{u}", f"{u}@x.com", "secret")
        user = User.login(f"u_{u}", "secret")
        self.assertIsNotNone(user)

    def test_login_wrong_password(self):
        u = _uid()
        User.register(f"u_{u}", f"{u}@x.com", "correct")
        self.assertIsNone(User.login(f"u_{u}", "wrong"))

    def test_duplicate_username(self):
        u = _uid()
        User.register(f"u_{u}", f"{u}@x.com", "abc")
        with self.assertRaises(Exception):
            User.register(f"u_{u}", f"{u}b@x.com", "abc")


class TestProfile(unittest.TestCase):
    def setUp(self):
        u = _uid()
        self.user = User.register(f"u_{u}", f"{u}@x.com", "pw")

    def test_initial_values(self):
        p = Profile(self.user.id)
        self.assertEqual(p.coins, 0)
        self.assertEqual(p.best_score, 0)

    def test_add_coins(self):
        p = Profile(self.user.id)
        p.add_coins(50)
        self.assertEqual(Profile(self.user.id).coins, 50)

    def test_spend_coins(self):
        p = Profile(self.user.id)
        p.add_coins(100)
        self.assertTrue(p.spend_coins(60))
        self.assertEqual(p.coins, 40)

    def test_spend_coins_insufficient(self):
        p = Profile(self.user.id)
        self.assertFalse(p.spend_coins(999))

    def test_update_score(self):
        p = Profile(self.user.id)
        p.update_score(42)
        p.update_score(30)
        p2 = Profile(self.user.id)
        self.assertEqual(p2.best_score, 42)
        self.assertEqual(p2.total_games, 2)


class TestScoreManager(unittest.TestCase):
    def test_add_and_reset(self):
        sm = ScoreManager()
        sm.add_point()
        sm.add_point(2)
        self.assertEqual(sm.get_score(), 3)
        self.assertEqual(sm.get_pipes_passed(), 2)
        sm.reset()
        self.assertEqual(sm.get_score(), 0)


class TestChallenges(unittest.TestCase):
    def setUp(self):
        u = _uid()
        self.user = User.register(f"u_{u}", f"{u}@x.com", "pw")

    def test_completes_at_target(self):
        ch = Challenge(self.user.id)
        self.assertTrue(ch.update_progress("pipes_10", 10))

    def test_not_completed_below_target(self):
        ch = Challenge(self.user.id)
        self.assertFalse(ch.update_progress("pipes_20", 5))


if __name__ == "__main__":
    unittest.main()
