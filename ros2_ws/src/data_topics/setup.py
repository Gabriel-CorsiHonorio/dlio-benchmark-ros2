from setuptools import find_packages, setup
from glob import glob

package_name = 'data_topics'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),

        # Install launch files
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),

        # Install yaml configs
        ('share/' + package_name + '/launch', glob('launch/*.yaml')),

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='gabriel',
    maintainer_email='corsihonoriog@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'data_topics_node = data_topics.data_topics_node:main'
        ],
    },
)
