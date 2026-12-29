import unittest

from scripts.ping_summary import summarise
from scripts.subnet_check import same_subnet


class SubnetCheckTests(unittest.TestCase):
    def test_assignment_examples(self):
        self.assertTrue(same_subnet("192.168.10.25", 24, "192.168.10.50", 24))
        self.assertFalse(same_subnet("192.168.10.25", 24, "192.168.20.50", 24))
        self.assertTrue(same_subnet("10.1.4.8", 16, "10.1.9.2", 16))

    def test_changed_address(self):
        self.assertFalse(same_subnet("192.168.10.25", 24, "192.168.11.50", 24))


class PingSummaryTests(unittest.TestCase):
    def test_assignment_samples(self):
        loss, average = summarise([4.2, 5.1, 4.8, None, 6.0, 5.4, 4.9, None, 5.2, 4.4])
        self.assertAlmostEqual(loss, 20.0)
        self.assertAlmostEqual(average, 5.0)

    def test_replacing_one_lost_sample(self):
        loss, average = summarise([4.2, 5.1, 4.8, 5.0, 6.0, 5.4, 4.9, None, 5.2, 4.4])
        self.assertAlmostEqual(loss, 10.0)
        self.assertAlmostEqual(average, 5.0)

    def test_empty_samples_rejected(self):
        with self.assertRaises(ValueError):
            summarise([])


if __name__ == "__main__":
    unittest.main()
