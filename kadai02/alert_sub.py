# SPDX-FileCopyrightText: 2026 Yamada Itsuki
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class AlertSubscriber(Node):
    def __init__(self):
        super().__init__('alert_sub')
        self.declare_parameter('cpu_threshold', 80.0)
        self.declare_parameter('mem_threshold', 80.0)
        self.create_subscription(Float32, 'cpu_usage', self.cpu_cb, 10)
        self.create_subscription(Float32, 'mem_usage', self.mem_cb, 10)

    def cpu_cb(self, msg):
        threshold = self.get_parameter('cpu_threshold').value
        if msg.data >= threshold:
            self.get_logger().warn(
                f'HIGH CPU: {msg.data:.1f}% (threshold: {threshold:.1f}%)'
            )
        else:
            self.get_logger().info(f'CPU: {msg.data:.1f}%')

    def mem_cb(self, msg):
        threshold = self.get_parameter('mem_threshold').value
        if msg.data >= threshold:
            self.get_logger().warn(
                f'HIGH MEM: {msg.data:.1f}% (threshold: {threshold:.1f}%)'
            )
        else:
            self.get_logger().info(f'MEM: {msg.data:.1f}%')


def main():
    rclpy.init()
    node = AlertSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
