cmake_minimum_required(VERSION 3.28)
project(sim_worlds)

find_package(ament_cmake REQUIRED)

# Install share files
install(DIRECTORY config launch worlds
  DESTINATION share/${PROJECT_NAME}
)

# Register the package with ament
ament_package()
