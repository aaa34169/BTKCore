# btkcore

Python binding of the [Biomechanical ToolKit (BTK)](https://github.com/Biomechanical-ToolKit/BTKCore),
a C++ library to read, modify and write the files of motion capture systems (C3D, TRB, TRC, ...).

This package is built from a [fork](https://github.com/aaa34169/BTKCore) of the original project
created by Arnaud Barré. It adds the support of Python 3.10 and later, and of NumPy 2.

## Installation

    pip install btkcore

The package is named `btkcore` but the module is still imported with `import btk`.
Do not install it in an environment which already contains the package `btk`
(from conda-forge or PyPI): both provide the module `btk`.

## Example

```python
import btk

reader = btk.btkAcquisitionFileReader()
reader.SetFilename("gait.c3d")
reader.Update()
acq = reader.GetOutput()

print(acq.GetPointFrequency(), acq.GetPointFrameNumber())
for i in range(acq.GetPointNumber()):
    point = acq.GetPoint(i)
    print(point.GetLabel(), point.GetValues().shape)

writer = btk.btkAcquisitionFileWriter()
writer.SetInput(acq)
writer.SetFilename("copy.c3d")
writer.Update()
```

The values given to `SetValues` must be a NumPy array of `float64`.

## License

BTK is distributed under the BSD 3-Clause license. The package also contains code from
Open3DMotion (BSD 3-Clause), Eigen (MPL 2.0), pugixml (MIT) and libb64 (public domain).
