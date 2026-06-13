import unittest
from contracts.aiescrow import AIEscrow

class TestAIEscrow(unittest.TestCase):
    def setUp(self):
        self.contract = AIEscrow()

    def test_create_job(self):
        job_id = self.contract.create_job("freelancer_addr", "Build a website", 1000)
        self.assertEqual(job_id, 0)

if __name__ == '__main__':
    unittest.main()
