import os.path

from setuptools import setup

version_py = os.path.join(os.path.dirname(__file__), 'vxi11', 'version.py')
with open(version_py, 'r') as f:
    d = dict()
    exec(f.read(), d)
    version = d['__version__']

setup(
    name = 'python-vxi11',
    description = 'Python VXI-11 driver for controlling instruments over Ethernet',
    version = version,
    long_description = '''This Python package supports the VXI-11 Ethernet
instrument control protocol for controlling VXI11 and LXI compatible instruments.''',
    author = 'Alex Forencich',
    author_email = 'alex@alexforencich.com',
    url = 'http://alexforencich.com/wiki/en/python-vxi11/start',
    download_url = 'http://github.com/python-ivi/python-vxi11/tarball/master',
    keywords = 'VXI LXI measurement instrument',
    license = 'MIT License',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Environment :: Console',
        'License :: OSI Approved :: MIT License',
        'Natural Language :: English',
        'Operating System :: OS Independent',
        'Intended Audience :: Science/Research',
        'Topic :: Scientific/Engineering :: Interface Engine/Protocol Translator',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: System :: Hardware :: Hardware Drivers',
        'Topic :: System :: Networking',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3 :: Only',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        ],
    python_requires='>=3.9',
    packages = ['vxi11'],
    install_requires=[
        "py-xdrlib>=4.0.2; python_version >= '3.13'",
    ],
    extras_require={
        'test': ['pytest'],
    },
    entry_points = {
        'console_scripts': [
            'vxi11-cli = vxi11.cli:main',
        ],
    },
)
