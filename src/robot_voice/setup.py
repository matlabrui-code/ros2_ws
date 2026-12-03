from setuptools import find_packages, setup

package_name = 'robot_voice'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='root@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'voice_node = robot_voice.voice_node:main',
        'voice_publisher = robot_voice.voice_publisher:main',
        'battery_server = robot_voice.battery_server:main',
        'battery_client = robot_voice.battery_client:main',
        ],
    },
)
