import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():

    # This section loads the controllers defined in the YAML file.
    # ROS controllers spawner node
    # This node finds the controller_manager and loads the controllers
    spawn_controllers = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "diff_drive_base_controller",
            "--controller-manager",
            "/controller_manager"
        ],
        output="screen",
    )
    
    # ROS node for joint_state_broadcaster
    # This controller publishes the state of all joints
    spawn_joint_state_broadcaster = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
            "--controller-manager",
            "/controller_manager"
        ],
        output="screen",
    )

    # Launch Description
    return LaunchDescription([
        spawn_joint_state_broadcaster,
        spawn_controllers,
    ])
