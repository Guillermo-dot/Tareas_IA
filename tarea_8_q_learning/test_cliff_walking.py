import unittest
from cliff_walking import CliffWalking, START, GOAL, train, evaluate

class CliffWalkingTests(unittest.TestCase):
    def setUp(self): self.env=CliffWalking()
    def test_north_from_start(self): self.assertEqual(self.env.step(START,'N'),((2,0),-1,False))
    def test_cliff_resets_but_does_not_terminate(self): self.assertEqual(self.env.step(START,'E'),(START,-100,False))
    def test_goal_transition(self): self.assertEqual(self.env.step((2,11),'S'),(GOAL,-1,True))
    def test_bump_keeps_position(self): self.assertEqual(self.env.step((0,0),'N'),((0,0),-1,False))
    def test_trained_greedy_solution(self):
        env,q,_=train(); path,total=evaluate(env,q)
        self.assertEqual(len(path)-1,13); self.assertEqual(total,-13)
        self.assertEqual(path[1],(2,0)); self.assertEqual(path[-2],(2,11))

if __name__=='__main__': unittest.main()
