from setuptools import setup, find_packages

setup(
    name="MyPackage",              # Replace with your package name 
    version="0.1.0",               # Initial version
    packages=find_packages(exclude=['tests']),      # Automatically find packages in the directory
    license="MIT",               # Choose a license
    description="A sample Python package",  # Short description of the package
    long_description=open("README.md").read(),  # Long description from README file
    install_requires=['numpy'],          # List your package dependencies here
    url="http://github.com/<username>/<package-name>",  # Replace with your package URL
    author="<Your Name>",            # Replace with your name         
    author_email=" <Your Email> "          # Replace with your email
)