import unittest
from knowledge_retrieval import retrieve, answer
class TestRetrieval(unittest.TestCase):
    def test_refund(self): self.assertEqual(retrieve("refunds")[0][0],"policy")
    def test_access(self): self.assertEqual(retrieve("password")[0][0],"access")
    def test_unknown(self): self.assertEqual(retrieve("zzzz"),[])
    def test_citation(self): self.assertIn("[source: incident]",answer("outages"))
    def test_empty(self): self.assertEqual(retrieve(""),[])
    def test_k(self):
        with self.assertRaises(ValueError): retrieve("refund",k=0)
