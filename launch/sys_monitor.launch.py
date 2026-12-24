# SPDX-FileCopyrightText: 2026 Yamada Itsuki
# SPDX-License-Identifier: BSD-3-Clause

import launch
import launch_ros.actions


def generate_launch_description():
    monitor_pub = launch_ros.actions.Node(
        package='kadai02',
        executable='monitor_pub',
    )
    alert_sub = launch_ros.actions.Node(
        package='kadai02',
        executable='alert_sub',
        output='screen',
    )
    return launch.LaunchDescription([monitor_pub, alert_sub])
