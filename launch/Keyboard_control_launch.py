import os

from launch import LaunchDescription
from launch.actions import GroupAction
from launch.actions import SetEnvironmentVariable, OpaqueFunction
from launch_ros.actions import Node

def launch_setup(context, *args, **kwargs):
    # Keyboard Control
    keyboard_control = [
        Node(
            package='keyboard_control',
            executable='keyboard_control_plus',
            name='keyboard_control',            
            output='screen',
            prefix="xterm -hold -e",
            parameters=[{
                "linear_v_inc": 0.1,
                "angular_v_inc": 0.3,
                "publish_topic": "/cmd_vel"
            }]   
        ),
    ]    
    

    actions=[]
    actions.extend(keyboard_control)    
    return[
        GroupAction
        (
            actions=actions
        )
    ]


def generate_launch_description():

    return LaunchDescription([
        # Set env var to print messages to stdout immediately
        SetEnvironmentVariable('RCUTILS_LOGGING_BUFFERED_STREAM', '1'),
        OpaqueFunction(function = launch_setup)
    ])