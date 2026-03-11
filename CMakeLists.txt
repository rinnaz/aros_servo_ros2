cmake_minimum_required(VERSION 3.8)
project(aros_servo_ros2)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(ethercat_driver REQUIRED)
find_package(ethercat_interface REQUIRED)
find_package(ethercat_generic_cia402_drive REQUIRED)

# Install config files so FindPackageShare() can locate them at runtime
install(
  DIRECTORY config description launch
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS
  scripts/test_jtc.py
  scripts/test_jvc.py
  scripts/fault_reset.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
