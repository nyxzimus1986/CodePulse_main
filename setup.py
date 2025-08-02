from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="codepulse-monitor",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A Python file monitoring application that automatically reloads scripts when changes are detected",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/codepulse-monitor",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Tools",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "codepulse-monitor=main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["config/*.json", "assets/**/*"],
    },
)
