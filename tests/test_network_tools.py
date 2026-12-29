"""Automated tests for the assignment's Python examples."""
import unittest

from scripts.subnet_check import same_subnet
from scripts.ping_summary import summarise


class TestSubnetCheck(unittest.TestCase):
    def test_same_24_subnet(self):
        self.assertTrue(same_subnet("192.168.10.25", 24, "192.168.10.50", 24))

    def test_different_subnets(self):
        self.assertFalse(same_subnet("192.168.10.25", 24, "192.168.20.50", 24))

    def test_same_16_subnet(self):
        self.assertTrue(same_subnet("10.1.4.8", 16, "10.1.9.2", 16))

    def test_host_boundary(self):
        self.assertFalse(same_subnet("192.168.10.255", 24, "192.168.11.1", 24))

    def test_invalid_address_rejected(self):
        with self.assertRaises(ValueError):
            same_subnet("999.1.1.1", 24, "192.168.1.2", 24)


class TestPingSummary(unittest.TestCase):
    def test_assignment_sample(self):
        loss, average = summarise([4.2, 5.1, 4.8, None, 6.0, 5.4, 4.9, None, 5.2, 4.4])
        self.assertAlmostEqual(loss, 20.0)
        self.assertAlmostEqual(average, 5.0)

    def test_zero_loss(self):
        loss, average = summarise([2.0, 4.0, 6.0])
        self.assertAlmostEqual(loss, 0.0)
        self.assertAlmostEqual(average, 4.0)

    def test_all_lost(self):
        loss, average = summarise([None, None])
        self.assertAlmostEqual(loss, 100.0)
        self.assertAlmostEqual(average, 0.0)

    def test_empty_input_rejected(self):
        with self.assertRaises(ValueError):
            summarise([])


from scripts.campus_topology_sim import campus_tree, connected, remove_link, star_topology
from scripts.b3_impairment_model import estimate_rtt


class TestCampusTopologySimulation(unittest.TestCase):
    def test_star_endpoint_failure_is_local(self):
        graph = star_topology()
        remove_link(graph, "SW-LAB", "PC1")
        self.assertFalse(connected(graph, "PC1", "PRINTER"))
        self.assertTrue(connected(graph, "PC2", "PRINTER"))

    def test_single_homed_building_failure(self):
        graph = campus_tree()
        remove_link(graph, "CORE", "LIB-DIST")
        self.assertFalse(connected(graph, "LIB-PC", "FILE-SERVER"))
        self.assertTrue(connected(graph, "ADMIN-PC", "FILE-SERVER"))


class TestB3AnalyticalModel(unittest.TestCase):
    def test_symmetric_delay_assumption(self):
        self.assertEqual(estimate_rtt(80), 160)

    def test_negative_delay_rejected(self):
        with self.assertRaises(ValueError):
            estimate_rtt(-1)


if __name__ == "__main__":
    unittest.main()
