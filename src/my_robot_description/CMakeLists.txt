cmake_minimum_required(VERSION 3.28)
project(my_robot_description)

find_package(ament_cmake REQUIRED)

# Install launch files
install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# Install SDF model files
install(DIRECTORY sdf
  DESTINATION share/${PROJECT_NAME}
)

# Install the package.xml
install(FILES package.xml
  DESTINATION share/${PROJECT_NAME}
)

# Register the package with ament
ament_package()
