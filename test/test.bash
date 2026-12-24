#!/bin/bash -xv
# SPDX-FileCopyrightText: 2026 Yamada Itsuki
# SPDX-License-Identifier: BSD-3-Clause

set -e

source /opt/ros/humble/setup.bash
colcon build
source "$(pwd)/install/setup.bash"

timeout 10 ros2 launch kadai02 sys_monitor.launch.py > /tmp/kadai02.log 2>&1 || true
cat /tmp/kadai02.log
cat /tmp/kadai02.log | grep -q 'CPU:'
cat /tmp/kadai02.log | grep -q 'MEM:'

ros2 run kadai02 monitor_pub > /dev/null 2>&1 &
PUB_PID=$!
timeout 10 ros2 run kadai02 alert_sub --ros-args -p cpu_threshold:=0.0 -p mem_threshold:=0.0 > /tmp/kadai02_warn.log 2>&1 || true
kill $PUB_PID || true

cat /tmp/kadai02_warn.log
cat /tmp/kadai02_warn.log | grep -q 'HIGH CPU:'
cat /tmp/kadai02_warn.log | grep -q 'HIGH MEM:'
