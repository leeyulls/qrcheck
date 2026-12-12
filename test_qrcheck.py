import unittest
from qrcheck import build_wifi_payload

class TestQrCheck(unittest.TestCase):
    def test_escapes_special_chars(self):
        p = build_wifi_payload("Cafe;Guest", "pass:123", "WPA")
        self.assertEqual(p, "WIFI:T:WPA;S:Cafe\\;Guest;P:pass\\:123;;")

if __name__ == "__main__":
    unittest.main()
