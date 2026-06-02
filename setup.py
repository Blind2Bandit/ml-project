from setuptools import find_packages,setup
from typing import List

MINUS_E = '-e .'
def get_requirements(file_path:str)->List[str]:
    '''
    this function will return the list of requirements
    '''
    requirements=[]
    with open(file_path) as f:
        requirements = f.readlines()
        requirements = [req.replace('\n','') for req in requirements]
    if MINUS_E in requirements:
        requirements.remove(MINUS_E)
    return requirements

setup(
    name='mlproject',
    version='0.0.1',
    author='krishna',
    author_email='kpbehara10@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)