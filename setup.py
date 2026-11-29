from setuptools import setup, find_packages

setup(
    name="prank-whatsapp",
    version="1.0.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "prank-whatsapp=prank_whatsapp.cli:main",
        ],
    },
)
