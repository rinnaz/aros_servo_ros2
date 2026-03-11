#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from control_msgs.msg import DynamicInterfaceGroupValues, InterfaceValue
from time import sleep


class FaultResetNode(Node):
    def __init__(self):
        super().__init__("fault_reset_node")
        self.publisher = self.create_publisher(
            DynamicInterfaceGroupValues, "/fault_reset_controller/commands", 10
        )
        # Give publisher time to connect, then run
        self.timer = self.create_timer(0.25, self.run)

    def build_msg(self, value: float) -> DynamicInterfaceGroupValues:
        msg = DynamicInterfaceGroupValues()
        msg.interface_groups = ["joint_1"]
        iv = InterfaceValue()
        iv.interface_names = ["reset_fault"]
        iv.values = [value]
        msg.interface_values = [iv]
        return msg

    def run(self):
        self.timer.cancel()  # run once only
        self.get_logger().info("Sending fault reset pulse (0 -> 1 -> 0)...")
        self.publisher.publish(self.build_msg(0.0))
        sleep(0.025)
        self.publisher.publish(self.build_msg(1.0))
        sleep(0.025)
        self.publisher.publish(self.build_msg(0.0))
        self.get_logger().info("Done.")
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(FaultResetNode())


if __name__ == "__main__":
    main()
