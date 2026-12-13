import btk
import numpy
import unittest
import _TDDConfigure


class RegressionTest(unittest.TestCase):

    def test_SetValuesInvalidInputKeepsData(self):
        # The data were erased when the type or the shape was not supported.
        point = btk.btkPoint('LASI', 5)
        point.SetValues(numpy.ones((5, 3)))
        with self.assertRaises(ValueError):
            point.SetValues(numpy.zeros((5, 3), dtype=int))
        with self.assertRaises(ValueError):
            point.SetValues(numpy.zeros((5, 2)))
        numpy.testing.assert_array_equal(point.GetValues(), numpy.ones((5, 3)))

    def test_HPFEndOfFile(self):
        # Endless loop with a C++11 standard library: seekg() clears the EOF bit.
        reader = btk.btkAcquisitionFileReader()
        reader.SetFilename(_TDDConfigure.TDD_FilePathIN + 'HPFSamples/Run_number_34_VTT_Rep_1.6.hpf')
        reader.Update()
        self.assertGreater(reader.GetOutput().GetAnalogNumber(), 0)

    def test_EmptyXMOVERaises(self):
        # The process was killed due to the dynamic exception specifications.
        reader = btk.btkAcquisitionFileReader()
        reader.SetFilename(_TDDConfigure.TDD_FilePathIN + 'XMOVESamples/testReadWriteEmptyXMove.xmove')
        self.assertRaises(RuntimeError, reader.Update)

    def test_EMGFrameNumber(self):
        # Same issue with the two parts of the number of frames.
        reader = btk.btkAcquisitionFileReader()
        reader.SetFilename(_TDDConfigure.TDD_FilePathIN + 'EliteSamples/1123xa01/1123xa01.EMG')
        reader.Update()
        self.assertEqual(reader.GetOutput().GetAnalogFrameNumber(), 4564)

    def test_TRBDataAddress(self):
        # The two halves of the address were read in an order left to the compiler.
        reader = btk.btkAcquisitionFileReader()
        reader.SetFilename(_TDDConfigure.TDD_FilePathIN + 'TRBSamples/HHStatic_OneFrame.trb')
        reader.Update()
        self.assertEqual(reader.GetOutput().GetPointFrameNumber(), 247)
        self.assertEqual(reader.GetOutput().GetPointNumber(), 37)
