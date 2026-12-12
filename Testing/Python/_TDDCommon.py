import unittest

import EventTest
import AnalogTest
import PointTest
import ForcePlatformTypesTest
import EventCollectionTest
import PointCollectionTest
import MetaDataInfoTest
import MetaDataTest
import AcquisitionTest
import WrenchTest
import IMUTypesTest

def suite():
    suite = unittest.TestSuite()
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(EventTest.EventTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(AnalogTest.AnalogTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(PointTest.PointTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(ForcePlatformTypesTest.ForcePlatformTypesTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(EventCollectionTest.EventCollectionTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(PointCollectionTest.PointCollectionTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(MetaDataInfoTest.MetaDataInfoTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(MetaDataTest.MetaDataTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(AcquisitionTest.AcquisitionTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(WrenchTest.WrenchTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(IMUTypesTest.IMUTypesTest))
    return suite