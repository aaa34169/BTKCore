# SWIG 4.1 is the first version to support Python 3.12
FIND_PACKAGE(SWIG 4.1 REQUIRED COMPONENTS python)
FIND_PACKAGE(Python REQUIRED COMPONENTS Interpreter Development.Module NumPy)

IF (UNIX AND NOT APPLE AND HAVE_64_BIT AND NOT BUILD_SHARED_LIBS)
  # Force to build library (Common, IO, ...) as shared objects for Linux 64-bit.
  # See issue 9: http://code.google.com/p/b-tk/issues/detail?id=9
  MESSAGE(STATUS "\n-------------------------------------------------------------------------")
  MESSAGE(STATUS "WARNING: Due to the impossibility to mix static and dynamic library under\nLinux 64-bit, BTK is set to build shared libraries.")
  MESSAGE(STATUS "-------------------------------------------------------------------------")
  SET(BUILD_SHARED_LIBS TRUE CACHE BOOL "This option is fixed because you cannot mix static and dynamic library under Linux 64-bit." FORCE)
ENDIF (UNIX AND NOT APPLE AND HAVE_64_BIT AND NOT BUILD_SHARED_LIBS)

INCLUDE(${SWIG_USE_FILE})

INCLUDE_DIRECTORIES(${Python_INCLUDE_DIRS})
INCLUDE_DIRECTORIES(${Python_NumPy_INCLUDE_DIRS})
INCLUDE_DIRECTORIES(${CMAKE_CURRENT_SOURCE_DIR})
INCLUDE_DIRECTORIES("${BTK_SOURCE_DIR}/Utilities/SWIG")

#SWIG_EXPORT_ITERATOR_METHODS
SET(CMAKE_SWIG_FLAGS "")
SET(CMAKE_SWIG_OUTDIR "${BTK_EXECUTABLE_PATH}")

SET(BTKSWIG_CPP_SRCS 
    btkCommonSwig.cpp
    btkIOSwig.cpp
    btkBasicFiltersSwig.cpp)
    
SET_SOURCE_FILES_PROPERTIES(btkSwig.i PROPERTIES CPLUSPLUS ON)
SET_SOURCE_FILES_PROPERTIES(btkSwig.i PROPERTIES SWIG_FLAGS "-includeall")

SWIG_ADD_LIBRARY(btk TYPE MODULE LANGUAGE python SOURCES btkSwig.i ${BTKSWIG_CPP_SRCS})

# Python extension modules on Windows must have the extension ".pyd" instead of ".dll" since Python 2.5.
IF(WIN32 AND NOT CYGWIN)
  SET_TARGET_PROPERTIES(${SWIG_MODULE_btk_REAL_NAME} PROPERTIES SUFFIX ".pyd")
ENDIF(WIN32 AND NOT CYGWIN)

SET(BTK_SWIG_LINK_LIBRARIES
    BTKCommon
    BTKIO
    BTKBasicFilters)

TARGET_LINK_LIBRARIES(btk PRIVATE Python::Module ${BTK_SWIG_LINK_LIBRARIES})
IF(MINGW)
  # Do not depend on the runtime DLLs of MinGW
  TARGET_LINK_OPTIONS(btk PRIVATE -static)
ENDIF(MINGW)

# Files used to build the Python wheel (see pyproject.toml)
INSTALL(TARGETS btk
  RUNTIME DESTINATION . COMPONENT Python
  LIBRARY DESTINATION . COMPONENT Python)
INSTALL(FILES "${CMAKE_SWIG_OUTDIR}/btk.py" DESTINATION . COMPONENT Python)
