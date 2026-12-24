# SPDX-FileCopyrightText: 2026 Yamada Itsuki
# SPDX-License-Identifier: BSD-3-Clause

import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'kadai02'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools', 'psutil'],
    zip_safe=True,
    maintainer='Yamada Itsuki',
    maintainer_email='itsu0079@gmail.com',
    description='ROS 2 package to monitor CPU and memory usage',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'monitor_pub = kadai02.monitor_pub:main',
            'alert_sub = kadai02.alert_sub:main',
        ],
    },
)
