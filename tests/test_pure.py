import sys
import unittest


@unittest.skipUnless(sys.platform == "darwin", "needs pyobjc")
class Pure(unittest.TestCase):
    def test_keycodes(self):
        from iphone_harness import mirror
        self.assertEqual(mirror._keycode_for("a"), (0, False))
        self.assertEqual(mirror._keycode_for("A"), (0, True))
        self.assertIsNone(mirror._keycode_for("😀")[0])

    def test_can_type(self):
        from iphone_harness import mirror
        self.assertTrue(mirror.can_type("hello world\nIG 123"))
        self.assertFalse(mirror.can_type("hi 📱"))

    def test_is_blocked(self):
        from iphone_harness import helpers
        self.assertTrue(helpers.is_blocked(["Instagram", "iPhone in Use"]))
        self.assertTrue(helpers.is_blocked(["Please LOCK YOUR IPHONE now"]))
        self.assertFalse(helpers.is_blocked(["Home", "Weather"]))


if __name__ == "__main__":
    unittest.main()
