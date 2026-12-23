# SPDX-FileCopyrightText: 2026 Yamada Itsuki
# SPDX-License-Identifier: BSD-3-Clause

import psutil
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class MonitorPublisher(Node):
    def __init__(self):
        super().__init__('monitor_pub')
        self.cpu_pub = self.create_publisher(Float32, 'cpu_usage', 10)
        self.mem_pub = self.create_publisher(Float32, 'mem_usage', 10)
        psutil.cpu_percent(interval=None)
        self.create_timer(1.0, self.cb)

    def cb(self):
        cpu_msg = Float32()
        mem_msg = Float32()
        cpu_msg.data = float(psutil.cpu_percent(interval=None))
        mem_msg.data = float(psutil.virtual_memory().percent)
        self.cpu_pub.publish(cpu_msg)
        self.mem_pub.publish(mem_msg)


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
