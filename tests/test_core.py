import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import evaluate, split_sentences
class GroundedLensTests(unittest.TestCase):
 def test_overlap_finds_support(self):
  r=evaluate("The server uses TLS encryption.",["The server uses TLS encryption for data in transit."],.3); self.assertTrue(r["sentences"][0]["supported_by_heuristic"])
 def test_unrelated_claim_flagged(self): self.assertFalse(evaluate("Mars has blue oceans.",["TLS protects network traffic."],.2)["sentences"][0]["supported_by_heuristic"])
 def test_sentence_split(self): self.assertEqual(len(split_sentences("One. Two!")),2)
