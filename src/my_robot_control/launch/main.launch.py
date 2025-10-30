from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import (
    PathJoinSubstitution
)
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                PathJoinSubstitution(
                    [
                        FindPackageShare('sim_worlds'),
                        'launch',
                        'simple_cave.launch.py',
                    ]
                )
            ]
        ),
    )

    spawn_robot = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                PathJoinSubstitution(
                    [
                        FindPackageShare('my_robot_description'),
                        'launch',
                        'spawn_robot.launch.py',
                    ]
                )
            ]
        ),
    )

    robot_control = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                PathJoinSubstitution(
                    [
                        FindPackageShare('my_robot_control'),
                        'launch',
                        'robot_control.launch.py',
                    ]
                )
            ]
        ),
    )


    return LaunchDescription([
        gazebo,
        spawn_robot,
        robot_control
    ])
