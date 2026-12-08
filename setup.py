from setuptools import find_packages, setup

package_name = "dome_control"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    package_data={
        package_name: [
            "../control_config.json",
            "../maps/*.yaml",
            "../maps/*.pgm",
            "../docs/*.txt",
        ],
    },
    install_requires=["setuptools", "click", "prompt_toolkit"],
    # colcon test runs pytest only if it is declared here.
    extras_require={"test": ["pytest"]},
    zip_safe=True,
    maintainer="your_name",
    maintainer_email="your_email@example.com",
    description="DOME robot control package",
    license="TODO: License declaration",
    entry_points={
        "console_scripts": [
            "run = dome_control.main:main",
            "behavior_manager = dome_control.nodes.behavior_manager_node:main",
            "describe_scene_stub = dome_control.nodes.describe_scene_stub_node:main",
            "spin_survey_node = dome_control.nodes.spin_survey_node:main",
        ],
    },
)
