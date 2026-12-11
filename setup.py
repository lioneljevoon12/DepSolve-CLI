from setuptools import setup, find_namespace_packages

setup(
    name="depsolve",
    version="1.0.0",
    description="Package dependency resolver CLI berbasis graph",
    packages=find_namespace_packages(include=["src", "src.*"]),
    py_modules=["main"],
    install_requires=[
        "click",
        "rich",
        "SQLAlchemy",
        "PyMySQL",
        "python-dotenv",
    ],
    entry_points={"console_scripts": ["depsolve = main:cli"]},
    python_requires=">=3.9",
)
