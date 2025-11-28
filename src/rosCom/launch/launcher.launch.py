from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package = "rosCom",
            executable = "finger1",
            name = "serialFinger1",
            output = "screen",
        ),
        
        Node(
            package = "rosCom",
            executable = "fs1",
            name = "serialSensor1",
            output = "screen",
        ),
        Node(
            package = "rosCom",
            executable = "connect",
            name = "serialConnect",
            output = "screen",
        ),
    ])