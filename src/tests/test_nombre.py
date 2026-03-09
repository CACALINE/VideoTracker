import unittest
import sys
sys.path.append("../")
from nombre.nombre import Integers

class Test_nombre(unittest.TestCase):

    def setUp(self) -> None:
        self.__intergers = [12, 0, 1, 100, 1250]
        self.__number = Integers()
        
    def tearDown(self):
        pass
        
    def test_encode(self):
        encode = []
        for n in self.__intergers:
            encode.append(self.__number.encode(n))
        self.assertTrue(encode == [[2,1],
                                   [0],
                                   [1],
                                   [0,0,1],
                                   [0,5,2,1]])
        
    def test_multiplyBy2(self):
        multiplied = []
        for n in self.__intergers:
            multiplied.append(self.__number.multiply_by(n, 2))
        self.assertTrue(multiplied == [[4,2],
                                       [0],
                                       [2],
                                       [0,0,2],
                                       [0,0,5,2]])
        
    def test_multiplyBy9(self):
        multiplied = []
        for n in self.__intergers:
            multiplied.append(self.__number.multiply_by(n, 9))
        print(multiplied)
        self.assertEqual(multiplied, [[8,0,1],
                                      [0],
                                      [9],
                                      [0,0,9],
                                      [0,5,2,1,1]])



    
if __name__ == '__main__':
    unittest.main(verbosity=2)
    
    