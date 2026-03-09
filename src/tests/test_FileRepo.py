import unittest
import coverage
from ..controllers.FileRepo import FileRepo

# Initialiser la couverture de code
cov = coverage.Coverage()
cov.start()


class MyTestClass(unittest.TestCase):

    def test_transformData2CSV_with_empty_data(self):
        file_repo = FileRepo()
        times = []
        points = []
        sep = ","
        expected_result = ""
        result = file_repo.transformData2CSV(times, points, sep)
        self.assertEqual(result, expected_result)

    def test_transformData2CSV_with_valid_data(self):
        file_repo = FileRepo()
        times = [1, 2, 3]
        points = [(0, 0), (1, 1), (2, 2)]
        sep = ","
        expected_result = "1,0,0\n2,1,1\n3,2,2"
        result = file_repo.transformData2CSV(times, points, sep)
        self.assertEqual(result, expected_result)

    def test_export2CSV_with_invalid_filename(self):
        file_repo = FileRepo()
        times = [1, 2, 3]
        points = [(0, 0), (1, 1), (2, 2)]
        filename = ""
        sep = ","
        with self.assertRaises(Exception) as context:
            file_repo.export2CSV(times, points, filename, sep)
        self.assertTrue("Error while writing to file" in str(context.exception))

if __name__ == '__main__':
    unittest.main()
