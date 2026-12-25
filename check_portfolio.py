import os
import unittest
from unittest.mock import patch

with patch.dict(os.environ, BOT_TOKEN="offline", ADMIN_IDS="1", DB_PASSWORD="offline"):
    import utils


class Phone(unittest.TestCase):
    def test_valid(self):
        for phone in ("+7 (000) 000-00-00", "80000000000", "70000000000"):
            self.assertTrue(utils.validate_phone(phone))
            self.assertEqual(utils.normalize_phone(phone), "+70000000000")

    def test_invalid(self):
        for phone in ("+70000", "7abc0000000000", None, "", "++70000000000"):
            self.assertFalse(utils.validate_phone(phone))

    def test_terminal_status(self):
        for status in utils.ORDER_STATUSES[-2:]:
            self.assertEqual(utils.get_next_status(status), status)


if __name__ == "__main__":
    unittest.main()
