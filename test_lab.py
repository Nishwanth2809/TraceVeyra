import unittest
from app import simulate, Engine

class TestLab(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine=Engine(simulate(['Healthy']*36)[3:])
        cls.records=simulate(['Healthy','Healthy','Activation','Payments','Checkout'])[1:]

    def test_full(self):
        for r,label in zip(self.records,['Healthy','Activation','Payments','Checkout']):
            self.assertEqual(self.engine.rank(r['spans'],'full')['adaptive'],label)

    def test_mask(self):
        result=self.engine.rank(self.records[1]['spans'],'nolog')
        self.assertTrue(all(row['log'] is None for row in result['ranking']))
        self.assertEqual(result['adaptive'],'Activation')

    def test_abstain(self):
        self.assertEqual(self.engine.rank(self.records[1]['spans'],'status')['adaptive'],'Inconclusive')

    def test_outcome(self):
        self.assertEqual([(r['charges'],r['access']) for r in self.records],[(1,True),(1,False),(0,False),(0,False)])

if __name__=='__main__':
    unittest.main()
