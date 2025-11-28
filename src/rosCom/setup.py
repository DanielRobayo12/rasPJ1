from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'rosCom'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='daniel-robayo',
    maintainer_email='daniel-robayo@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'transmitter = rosCom.transmitter:main',
            'finger1 = rosCom.finger1:main',
            'finger2 = rosCom.finger2:main',
            'finger3 = rosCom.finger3:main',
            'finger4 = rosCom.finger4:main',
            'finger5 = rosCom.finger5:main',
            'fs1 = rosCom.fs1:main',
            'fs2 = rosCom.fs2:main',
            'fs3 = rosCom.fs3:main',
            'fs4 = rosCom.fs4:main',
            'fs5 = rosCom.fs5:main',
            'connect = rosCom.connect:main',
        ],
    },
)
