import unittest
import gramschmidt as m

class T(unittest.TestCase):
    def test_orthonormal(self):
        basis = m.gram_schmidt([[1.0, 1.0], [1.0, 0.0]])
        dot = sum(a * b for a, b in zip(basis[0], basis[1]))
        self.assertAlmostEqual(dot, 0.0, places=9)
        self.assertAlmostEqual(sum(x * x for x in basis[0]), 1.0, places=9)

    def test_dependent(self):
        with self.assertRaises(ValueError):
            m.gram_schmidt([[1.0, 0.0], [2.0, 0.0]])


    def test_modified(self):
        basis = m.modified_gram_schmidt([[1.0, 1.0], [1.0, 0.0]])
        dot = sum(a * b for a, b in zip(basis[0], basis[1]))
        self.assertAlmostEqual(dot, 0.0, places=9)
        self.assertAlmostEqual(sum(x * x for x in basis[1]), 1.0, places=9)

if __name__ == "__main__":
    unittest.main()
