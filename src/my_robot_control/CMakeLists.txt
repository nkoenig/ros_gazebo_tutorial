cmake_minimum_required(VERSION 3.28)
project(my_robot_control)

find_package(ament_cmake REQUIRED)

# Install config and launch files
install(DIRECTORY config launch
  DESTINATION share/${PROJECT_NAME}
)

# Register the package with ament
ament_package()
