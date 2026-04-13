from pathlib import Path

from setuptools import find_packages, setup


README = Path(__file__).with_name("README.md").read_text(encoding="utf-8")

setup(
    name="InterVelo",
    version="0.1.2",
    author="YurouWang",
    author_email="rapunzel@sjtu.edu.cn",
    description="A deep learning framework to simutaneously learn the pseudotime and RNA velocity.",
    long_description=README,
    long_description_content_type="text/markdown",
    url="https://github.com/sd68515/InterVelo_py311",
    project_urls={
        "Upstream": "https://github.com/yurouwang-rosie/InterVelo",
        "Benchmarking context": "https://github.com/vikkihuangkexin/VelocityBenchmarking",
    },
    packages=find_packages(),
    install_requires=[
        "numpy>=1.26,<2.0",
        "numba>=0.65,<0.66",
        "pandas>=2.1,<3.0",
        "scvelo>=0.3,<0.4",
        "torch>=2.5,<2.6",
        "torchdiffeq>=0.2.2,<0.3",
        "scanpy>=1.11,<1.12",
        "anndata>=0.11,<0.13",
        "scipy>=1.12,<2.0",
        "tqdm>=4.66",
        "scikit-learn>=1.5,<1.9",
        "matplotlib>=3.8,<3.11",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10,<3.12",
    entry_points={
        "console_scripts": [
            "InterVelo=InterVelo.main:main",
        ],
    },
)
