from setuptools import setup, find_packages

setup(
    name='truerng',
    version='0.1.0',
    description='Python library for TrueRNG hardware random number generators',
    author='Chris K Cockrum',
    url='https://ubld.it',
    packages=find_packages(exclude=['tests*']),
    python_requires='>=3.8',
    install_requires=[
        'pyserial',
    ],
    extras_require={
        'usb': ['pyusb'],
        'windows': ['winregistry>=0.8.3'],
        'test': ['matplotlib', 'numpy'],
        'words': ['nltk'],
        'all': ['pyusb', 'matplotlib', 'numpy', 'nltk'],
    },
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'Topic :: Security :: Cryptography',
        'Topic :: System :: Hardware',
        'Operating System :: Microsoft :: Windows',
        'Operating System :: POSIX :: Linux',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
    ],
)
