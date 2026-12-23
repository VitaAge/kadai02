# SPDX-FileCopyrightText: 2026 Yamda Itsuki
# SPDX-License-Identifier: BSD-3-Clause

import psutil
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class MonitorPublisher(Node):
    def __init__(self):
        super().__init__('monitor_pub')
        self.cpu_pub = self.create_publisher(Float32, 'cpu_usage', 10)
        psutil.cpu_percent(interval=None)
        self.create_timer(1.0, self.cb)

    def cb(self):
        msg = Float32()
        msg.data = float(psutil.cpu_percent(interval=None))
        self.cpu_pub.publish(msg)


def main():
    rclpy.init()
    node = MonitorPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
