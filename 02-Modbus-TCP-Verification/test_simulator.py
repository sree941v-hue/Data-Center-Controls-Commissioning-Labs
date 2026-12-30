import struct
import unittest
from simulator import response

class MockTests(unittest.TestCase):
    def test_normal_coils(self):
        self.assertEqual(response(struct.pack(">BHH", 1, 0, 4), "normal"), bytes([1,1,5]))
    def test_fault_coils(self):
        self.assertEqual(response(struct.pack(">BHH", 1, 0, 4), "fault"), bytes([1,1,2]))
    def test_voltage(self):
        self.assertEqual(response(struct.pack(">BHH", 3, 2, 1), "normal"), bytes([3,2])+struct.pack(">H",4800))
    def test_powerfail(self):
        self.assertEqual(response(struct.pack(">BHH", 3, 2, 1), "powerfail"), bytes([3,2,0,0]))
    def test_invalid_address(self):
        self.assertEqual(response(struct.pack(">BHH", 3, 30, 1), "normal"), bytes([0x83,2]))

if __name__ == "__main__":
    unittest.main()
