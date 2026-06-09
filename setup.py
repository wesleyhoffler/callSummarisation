from setuptools import find_packages, setup


setup(
    name="call-summarisation",
    version="0.1.0",
    description="A CLI tool for summarising call transcripts.",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.9",
    install_requires=[
        "openai>=1,<2",
        "python-dotenv>=1,<2",
    ],
    extras_require={
        "dev": [
            "pytest>=8,<9",
        ],
    },
    entry_points={
        "console_scripts": [
            "call-summarisation=call_summarisation.cli:main",
        ],
    },
)
