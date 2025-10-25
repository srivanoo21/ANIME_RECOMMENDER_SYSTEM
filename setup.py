from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="src",       # 🔹 use lowercase, underscores (Python package naming convention)
    version="0.1.0",
    author="Anoop",
    author_email="srivanoo21@gmail.com",  # optional but good practice
    description="An Anime Recommendation System using LLMs or embeddings",  # short project summary
    install_requires=requirements,
    packages=find_packages(),                
    include_package_data=True,      # ensures MANIFEST.in files (if any) are included
    python_requires=">=3.8",        # optional, but recommended
)