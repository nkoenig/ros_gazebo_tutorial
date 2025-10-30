# ROS & Gazebo Simulation Tutorial

This repository provides a hands-on tutorial for robotic simulation, based on the concepts from the paper "Advancing Robotic Simulation with ROS and Gazebo." It demonstrates how to create a world, build a robot, and control it using standard ROS tools.

## Features

* **World Creation**: A simple cave world based on the DARPA SubT Challenge, defined in SDF.
* **Robot Modeling**: A basic differential drive robot, also in SDF, complete with a chassis, wheels, joints, and a simulated LiDAR sensor.
* **ROS 2 Control**: Integration of the robot with `ros2_control` for  hardware deployment.
* **Containerized Environment**: A `Dockerfile` is provided to run the simulation in a reproducible environment.

## Prerequisites

* ROS Jazzy
* Gazebo (included with `ros-desktop-full` installation)

## Local Installation & Usage

1.  **Clone the Repository:**
    ```bash
    # Set up your ROS 2 workspace
    mkdir -p ~/ros2_ws/src
    cd ~/ros2_ws/src
    git clone [https://github.com/nkoenig/ros_gazebo_tutorial.git](https://github.com/nkoenig/ros_gazebo_tutorial.git)
    ```

2.  **Build the Workspace:**
    ```bash
    cd ~/ros2_ws
    colcon build --symlink-install
    ```

3.  **Run the Simulation:**
    ```bash
    # Source your workspace
    source ~/ros2_ws/install/setup.bash

    # Launch the main simulation launch file
    # This starts Gazebo, spawns the robot, and loads the controllers
    ros2 launch my_robot_control main.launch.py
    ```

4.  **Control the Robot:**
    Open a new terminal, source your workspace, and publish velocity commands:
    ```bash
    source ~/ros2_ws/install/setup.bash
    
    # Send a command to move forward
    ros2 topic pub /diff_drive_base_controller/cmd_vel geometry_msgs/msg/TwistStamped "{twist: {linear: {x: 1.0}, angular: {z: 0.0}}}"
    ```
