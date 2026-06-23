from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mjlfo',
    maintainer_email='531649077@qq.com',
    description='ROS 2 Python 学习示例包：基础节点、话题/服务通信、turtlesim 综合实验',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'py_node = my_py_pkg.my_node:main',
            'hello_world = my_py_pkg.hello_world:main',
            'publisher = my_py_pkg.publisher:main',
            'subscriber = my_py_pkg.subscriber:main',
            'server = my_py_pkg.server:main',
            'client = my_py_pkg.client:main',
            'turtle_find_mother = my_py_pkg.turtle_find_mother:main',
        ],
    },
)
