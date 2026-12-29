import unittest
from 会员系统 import 会员
class Test会员(unittest.TestCase):
    def test_折扣消费(self):
        m = 会员("陈缉熙",积分=0,折扣=0.8)
        m.消费(1000)
        self.assertEqual(m.积分,800)
        self.assertIsInstance(m.积分,int)
if __name__ == '__main__':
    unittest.main()