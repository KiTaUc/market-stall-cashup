import importlib.util,unittest
from pathlib import Path
s=importlib.util.spec_from_file_location('x',Path(__file__).parents[1]/'src/market_stall_cashup.py');x=importlib.util.module_from_spec(s);s.loader.exec_module(x)
class T(unittest.TestCase):
 def test_difference(self): self.assertEqual(x.close(100,50,0,10,140)['difference'],0)
if __name__=='__main__':unittest.main()
