from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import (
    LaunchConfiguration,
    PathJoinSubstitution
)
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    # Define the path to the world file
    world_path = PathJoinSubstitution(
        [
            FindPackageShare('sim_worlds'),
            'worlds',
            'simple_cave.sdf',
        ]
    )

    # Declare the 'world' launch argument
    world_arg = DeclareLaunchArgument(
        'world',
        default_value=world_path,
        description='Path to the Gazebo world file'
    )

    # Include the Gazebo launch description
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                PathJoinSubstitution(
                    [
                        FindPackageShare('ros_gz_sim'),
                        'launch',
                        'gz_sim.launch.py',
                    ]
                )
            ]
        ),
        launch_arguments={'gz_args': ['-r ', LaunchConfiguration('world')]}.items(),
    )

    # Bridge ROS topics and Gazebo messages for establishing communication
    gz_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        parameters=[
            {
                'config_file': PathJoinSubstitution(
                    [
                        FindPackageShare('sim_worlds'),
                        'config',
                        'ros_gz_bridge.yaml',
                    ]
                ),
                'qos_overrides./tf_static.publisher.durability': 'transient_local',
            }
        ],
        output='screen',
    )

    return LaunchDescription([
        world_arg,
        gz_bridge,
        gazebo
    ])
