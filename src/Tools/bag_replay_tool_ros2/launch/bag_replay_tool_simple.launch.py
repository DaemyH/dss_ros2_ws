#!/usr/bin/env python3
"""
Minimal launch file for bag_replay_tool_ros2

Usage:
    ros2 launch bag_replay_tool_ros2 bag_replay_tool_simple.launch.py
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """Generate minimal launch description for bag replay tool"""

    bag_replay_node = Node(
        package='bag_replay_tool_ros2',
        executable='bag_replay_tool_node',
        name='bag_replay_tool',
        output='screen',
    )

    return LaunchDescription([
        bag_replay_node,
    ])
