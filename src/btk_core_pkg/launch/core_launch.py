from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='btk_core_pkg',
            executable='minimal_node',
            name='master_node',
            output='screen',
            emulate_tty=True,
            parameters=[{'use_sim_time': True}]
        )
    ])
