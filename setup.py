#!/usr/bin/env python3
"""
Setup script for fake-user-generator package
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="fake-user-generator",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Generate realistic user data with accurate geographic information",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/fake-user-generator",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Testing",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.25.0",
    ],
    entry_points={
        "console_scripts": [
            "fake-users=fake_user_generator.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
