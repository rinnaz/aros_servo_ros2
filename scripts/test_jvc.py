#!/usr/bin/env python3

import math
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray


class SineVelocityController(Node):

    def __init__(self):
        super().__init__("sine_velocity_controller")

        # parameters
        self.frequency = 0.2
        self.amplitude = 1.5

        # publish velocity commands
        self.publisher = self.create_publisher(
            Float64MultiArray, "/velocity_controller/commands", 10
        )

        self.start_time = self.get_clock().now()

        # control loop
        self.timer = self.create_timer(0.01, self.update)

    def update(self):

        now = self.get_clock().now()
        t = (now - self.start_time).nanoseconds * 1e-9

        velocity = (
            self.amplitude
            * math.cos(2 * math.pi * self.frequency * t)
        )

        msg = Float64MultiArray()
        msg.data = [velocity]

        self.publisher.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = SineVelocityController()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
