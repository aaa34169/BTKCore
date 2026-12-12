import unittest

import AcquisitionUnitConverterTest
import AnalogOffsetRemoverTest
import DownsampleFilterTest
import ForcePlatformsExtractorTest
import GroundReactionWrenchFilterTest
import IMUsExtractorTest
import MergeAcquisitionFilterTest
import SeparateKnownVirtualMarkersFilterTest
import SubAcquisitionFilterTest
import VerticalGroundReactionForceGaitEventDetectorTest

def suite():
    suite = unittest.TestSuite()
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(AcquisitionUnitConverterTest.AcquisitionUnitConverterTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(AnalogOffsetRemoverTest.AnalogOffsetRemoverTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(DownsampleFilterTest.DownsampleFilterTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(ForcePlatformsExtractorTest.ForcePlatformsExtractorTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(GroundReactionWrenchFilterTest.GroundReactionWrenchFilterTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(IMUsExtractorTest.IMUsExtractorTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(MergeAcquisitionFilterTest.MergeAcquisitionFilterTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(SeparateKnownVirtualMarkersFilterTest.SeparateKnownVirtualMarkersFilterTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(SubAcquisitionFilterTest.SubAcquisitionFilterTest))
    suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(VerticalGroundReactionForceGaitEventDetectorTest.VerticalGroundReactionForceGaitEventDetectorTest))
    return suite
