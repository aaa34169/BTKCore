import unittest

import C3DFileIOTest
import C3DFileReaderTest
import C3DFileWriterTest
import RegressionTest

def suite():
    suite = unittest.TestSuite()
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(C3DFileIOTest.C3DFileIOTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(C3DFileReaderTest.C3DFileReaderTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(C3DFileWriterTest.C3DFileWriterTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(RegressionTest.RegressionTest))
    return suite