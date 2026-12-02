import unittest,tempfile,shutil,json
from pathlib import Path
from loader import Evidence,EvidenceError
class Tests(unittest.TestCase):
 def setUp(self): self.e=Evidence()
 def test_all_bytes(self):
  for id in self.e.entries:
   with self.subTest(id=id): self.assertTrue(self.e.read(id))
 def test_all_csv(self):
  for id,r in self.e.entries.items():
   if r['kind']=='csv':
    with self.subTest(id=id): self.assertTrue(self.e.table(id))
 def test_primary(self): self.assertEqual(len(self.e.table('PRIMARY90')),90)
 def test_ranking(self): self.assertEqual(self.e.table('T14')[0]['configuration_id'],'C02'); self.assertEqual(len(self.e.table('T14')),16)
 def test_coverage(self): self.assertEqual(self.e.table('T01')[0]['expected_observations'],'2224')
 def test_live(self): self.assertEqual(self.e.json('live_protection_report')['passed'],922)
 def test_gate(self): self.assertEqual(self.e.json('readiness_report')['gate'],'REVIEW_REQUIRED')
 def test_unknown(self):
  with self.assertRaises(EvidenceError): self.e.read('../secret')
 def test_type(self):
  with self.assertRaises(EvidenceError): self.e.table('F01')
 def test_tamper(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d); shutil.copytree(self.e.root,p/'e'); q=p/'e'/'T01.csv'; q.write_bytes(b'tampered')
   with self.assertRaises(EvidenceError): Evidence(p/'e').read('T01')
 def test_figures(self):
  for i in range(1,16): self.assertTrue(self.e.read(f'F{i:02}').startswith(b'\x89PNG'))
if __name__=='__main__': unittest.main(verbosity=2)
