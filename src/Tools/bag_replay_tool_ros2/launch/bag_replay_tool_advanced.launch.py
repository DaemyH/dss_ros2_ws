#!/usr/bin/env python3
"""
Advanced launch file for bag_replay_tool_ros2 with ros2_control integration

Features:
- Support for multiple replay tools in namespace
- Integration with RViz for visualization
- Clock bridge for synchronized simulation
"""

from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    LogInfo,
    IncludeLaunchDescription,
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from pathlib import Path


def generate_launch_description():
    """
    Generate advanced launch description for bag replay tool with visualization
    """

    # Get package share directory
    pkg_share = FindPackageShare('bag_replay_tool_ros2')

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
        description='Output mode (screen or log)'
    )

    use_rviz = DeclareLaunchArgument(
        'use_rviz',
        default_value='false',
        description='Launch RViz for visualization'
    )

    rviz_config = DeclareLaunchArgument(
        'rviz_config',
        default_value='default.rviz',
        description='RViz configuration file'
    )

    use_clock_bridge = DeclareLaunchArgument(
        'use_clock_bridge',
        default_value='false',
        description='Enable clock bridge for synchronized simulation'
    )

    # Bag replay tool node
    bag_replay_node = Node(
        package='bag_replay_tool_ros2',
        executable='bag_replay_tool_node',
        name=LaunchConfiguration('node_name'),
        namespace=LaunchConfiguration('namespace'),
        output=LaunchConfiguration('output'),
        emulate_tty=True,
        log_level='info',
    )

    # Optional: RViz node for visualization
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=[
            '-d',
            PathJoinSubstitution([
                pkg_share,
                'rviz',
                LaunchConfiguration('rviz_config'),
            ]),
        ],
        condition=launch.conditions.IfCondition(LaunchConfiguration('use_rviz')),
    )

    # Optional: Clock bridge for synchronized simulation time
    # This bridges /clock topic from bag to /clock topic for use by other nodes
    clock_bridge_node = Node(
        package='topic_tools',
        executable='relay',
        name='clock_bridge',
        arguments=[
            '/clock',
            '/clock',
        ],
        output='screen',
        condition=launch.conditions.IfCondition(LaunchConfiguration('use_clock_bridge')),
    )

    # Log messages
    log_start = LogInfo(msg='🎬 Starting Advanced ROS2 Bag Replay Tool...')
    log_rviz = LogInfo(msg='📊 RViz enabled for visualization')
    log_clock = LogInfo(msg='⏰ Clock bridge enabled for simulation time')

    return LaunchDescription([
        log_start,
        node_name,
        namespace,
        output,
        use_rviz,
        rviz_config,
        use_clock_bridge,
        bag_replay_node,
        rviz_node,
        clock_bridge_node,
    ])
