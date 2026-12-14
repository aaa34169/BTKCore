"""conda-build test: write a C3D file with markers, an analog channel and an event, and read it back."""
import os
import tempfile

import btk
import numpy as np

FRAMES, RATIO = 50, 10
rng = np.random.default_rng(0)
markers = {label: rng.uniform(-1000, 1000, (FRAMES, 3)) for label in ("LASI", "RASI")}
emg = rng.uniform(-1, 1, (FRAMES * RATIO, 1))

acq = btk.btkAcquisition()
acq.Init(0, FRAMES, 0, RATIO)
acq.SetPointFrequency(100.0)
for label, values in markers.items():
    point = btk.btkPoint(label, FRAMES)
    point.SetValues(values)
    acq.AppendPoint(point)
analog = btk.btkAnalog("EMG1", FRAMES * RATIO)
analog.SetValues(emg)
acq.AppendAnalog(analog)
acq.AppendEvent(btk.btkEvent("Foot Strike", 0.2, "Left", btk.btkEvent.Automatic))

with tempfile.TemporaryDirectory() as folder:
    filename = os.path.join(folder, "test.c3d")
    writer = btk.btkAcquisitionFileWriter()
    writer.SetInput(acq)
    writer.SetFilename(filename)
    writer.Update()
    reader = btk.btkAcquisitionFileReader()
    reader.SetFilename(filename)
    reader.Update()
    copy = reader.GetOutput()

    assert copy.GetPointFrameNumber() == FRAMES
    assert copy.GetAnalogFrequency() == 100.0 * RATIO
    for label, values in markers.items():
        np.testing.assert_allclose(copy.GetPoint(label).GetValues(), values, atol=0.1)
    np.testing.assert_allclose(copy.GetAnalog("EMG1").GetValues(), emg, atol=1e-3)
    assert copy.GetEventNumber() == 1
    assert copy.GetEvent(0).GetLabel() == "Foot Strike"
    del reader, writer, copy

print("btkcore with NumPy", np.__version__, "- C3D round trip OK")
