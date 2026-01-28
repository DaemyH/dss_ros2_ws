#!/usr/bin/env python3
"""
Launch file for bag_replay_tool_ros2
GUI tool for replaying ROS2 bag files with topic selection and playback control
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    """
    Generate launch description for bag replay tool
    
    This launch file starts the bag replay tool node with the GUI interface.
    The tool allows users to:
    - Select ROS2 bag files
    - Choose specific topics to replay
    - Control playback (play, pause, stop)
    - Adjust playback rate
    - Enable/disable loop mode
    - Use simulation time
    """

    # Declare launch arguments
    node_name = DeclareLaunchArgument(
        'node_name',
        default_value='bag_replay_tool',
        description='Name of the bag replay tool node'
    )

    namespace = DeclareLaunchArgument(
        'namespace',
        default_value='',
        description='Namespace for the bag replay tool node'
    )

    output = DeclareLaunchArgument(
        'output',
        default_value='screen',
        description='Output to show node logs (screen or log)'
    )

    # Create bag replay tool node
    bag_replay_node = Node(
        package='bag_replay_tool_ros2',
        executable='bag_replay_tool_node',
        name=LaunchConfiguration('node_name'),
        namespace=LaunchConfiguration('namespace'),
        output=LaunchConfiguration('output'),
        emulate_tty=True,  # Enable color output
        log_level='info',
        parameters=[],
    )

    # Log message
    log_start = LogInfo(msg='🎬 Starting ROS2 Bag Replay Tool...')

    return LaunchDescription([
        log_start,
        node_name,
        namespace,
        output,
        bag_replay_node,
    ])
