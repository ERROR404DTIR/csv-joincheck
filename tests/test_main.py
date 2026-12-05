import unittest,main
class Tests(unittest.TestCase):
 def test_match(self):
  a={'keys':{'x'},'empty':0,'duplicates':{}};self.assertEqual(main.compare(a,a)['matched_keys'],1)
 def test_many_to_many(self):
  a={'keys':{'x'},'empty':0,'duplicates':{'x':2}};self.assertEqual(main.compare(a,a)['many_to_many_keys'],['x'])
