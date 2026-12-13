from setuptools import setup, find_packages

setup(
    name="needle-zen",
    version="2.8.4",
    packages=find_packages(),
    install_requires=[
        "pandas>=2.1.0",
        "numpy>=1.26.0",
        "matplotlib>=3.8.0",
    ],
)
