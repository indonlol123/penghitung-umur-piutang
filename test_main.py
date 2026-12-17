import unittest
from datetime import date
from main import umur_piutang
class T(unittest.TestCase):
    def test_umur(self): self.assertEqual(umur_piutang(date(2026,11,17),date(2026,12,17)),(30,"1-30 hari"))
if __name__=="__main__": unittest.main()
