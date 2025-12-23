from setuptools import find_packages, setup

package_name = 'btk_core_pkg'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/core_launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Bahattin Yunus',
    maintainer_email='bahattinyunus@example.com',
    description='BTK Akademi ROS2 Masterclass Core Package',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'minimal_node = btk_core_pkg.minimal_node:main'
        ],
    },
)
