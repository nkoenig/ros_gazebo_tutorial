from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import (
    Command,
    FindExecutable,
    LaunchConfiguration,
    PathJoinSubstitution
)
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():

    # Define the path to the SDF file
    sdf_file = PathJoinSubstitution(
        [
            FindPackageShare('my_robot_description'),
            'sdf',
            'wheeled_robot.sdf',
        ]
    )

    robot_description_content = Command(
        [
            PathJoinSubstitution([FindExecutable(name='xacro')]),
            ' ',
            sdf_file,
        ]
    )

    robot_description = {'robot_description': robot_description_content}
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )

    # Launch configuration variables
    robot_name = LaunchConfiguration('robot_name')
    x_spawn = LaunchConfiguration('x_spawn')
    y_spawn = LaunchConfiguration('y_spawn')
    z_spawn = LaunchConfiguration('z_spawn')

    # Declare launch arguments
    declare_robot_name_arg = DeclareLaunchArgument(
        'robot_name',
        default_value='wheeled_robot',
        description='Name of the robot to spawn'
    )
    declare_x_spawn_arg = DeclareLaunchArgument(
        'x_spawn',
        default_value='0.0',
        description='x coordinate for spawning the robot'
    )
    declare_y_spawn_arg = DeclareLaunchArgument(
        'y_spawn',
        default_value='0.0',
        description='y coordinate for spawning the robot'
    )
    declare_z_spawn_arg = DeclareLaunchArgument(
        'z_spawn',
        default_value='0.5',
        description='z coordinate for spawning the robot'
    )

    # Node to spawn the robot in Gazebo
    # This uses the 'create' service from Gazebo to spawn an entity
    spawn_robot_node = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', robot_name,
            '-x', x_spawn,
            '-y', y_spawn,
            '-z', z_spawn
        ],
        output='screen'
    )

    return LaunchDescription([
        declare_robot_name_arg,
        declare_x_spawn_arg,
        declare_y_spawn_arg,
        declare_z_spawn_arg,
        spawn_robot_node,
        robot_state_publisher
    ])
