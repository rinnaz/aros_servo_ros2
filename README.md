# AROS servo ros2 example

## Dependencies

Install IgH Etherlab EtherCAT master and clone ethercat_driver_ros2 to your ROS2 workspace.
Also install following ROS2 dependencies:

```sh
# Example for ROS Jazzy

sudo apt install ros-jazzy-joint-trajectory-controller \
ros-jazzy-joint-state-broadcaster \
ros-jazzy-ros2-control \
ros-jazzy-ros2-controllers \
ros-jazzy-trajectory-msgs \
ros-jazzy-ros2-controllers \
ros-jazzy-controller-manager \
ros-jazzy-controller-interface \
ros-jazzy-gpio-controllers
```

# Configure

In `launch/ethercat_servo.launch.py` choose preferred controller (trajectory/velocity)

```python
    nodes = [
        control_node,
        robot_state_pub_node,
        joint_state_broadcaster_spawner,
        trajectory_controller_spawner,
        fault_reset_controller_spawner,
        # velocity_controller_spawner,
        # effort_controller_spawner,
    ]
```

In `config/aros_servo_ethercat.yaml` you would need to set correct effort scaling factors for you drive, as CIA402 uses % of rated torque for torque commands and states

In `description/config/motor_drive.config.xacro` you would should set joint limits

## Build

Inside your ros2 workspace call:

```sh
colcon build
```

## Launch

```sh
# Launch controllers
ros2 launch aros_servo_ros2 ethercat_servo.launch.py

# Reset fault
ros2 run aros_servo_ros2 fault_reset.py

# Run tests depending on controller type
ros2 run aros_servo_ros2 test_jtc.py
ros2 run aros_servo_ros2 test_jvc.py
```
