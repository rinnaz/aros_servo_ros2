#!/usr/bin/env python3

import math
import rclpy
from rclpy.node import Node

from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from sensor_msgs.msg import JointState


class SineTrajectory(Node):

    def __init__(self):
        super().__init__("sine_trajectory")

        self.joint_name = "joint_1"
        self.amplitude = 0.5
        self.frequency = 0.2
        self.duration = 10.0
        self.dt = 0.1

        self.offset = None

        self.publisher = self.create_publisher(
            JointTrajectory, "/trajectory_controller/joint_trajectory", 10
        )

        self.sub = self.create_subscription(
            JointState, "/joint_states", self.joint_state_callback, 10
        )

    def joint_state_callback(self, msg):

        if self.offset is not None:
            return

        if self.joint_name in msg.name:

            idx = msg.name.index(self.joint_name)
            self.offset = msg.position[idx]

            self.get_logger().info(f"Start position: {self.offset}")

            self.send_trajectory()

    def send_trajectory(self):

        traj = JointTrajectory()
        traj.joint_names = [self.joint_name]

        t = 0.0
        while t <= self.duration:

            point = JointTrajectoryPoint()

            pos = self.offset + self.amplitude * math.sin(
                2 * math.pi * self.frequency * t
            )

            point.positions = [pos]

            sec = int(t)
            nanosec = int((t - sec) * 1e9)

            point.time_from_start.sec = sec
            point.time_from_start.nanosec = nanosec

            traj.points.append(point)

            t += self.dt

        self.publisher.publish(traj)

        self.get_logger().info("Trajectory sent")


def main(args=None):

    rclpy.init(args=args)

    node = SineTrajectory()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
