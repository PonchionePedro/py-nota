from setuptools import setup

setup(
    cffi_modules=["src/pynota/build_ffi.py:ffibuilder"],
)
