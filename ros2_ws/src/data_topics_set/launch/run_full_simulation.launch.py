from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():

    pkg_share = get_package_share_directory('data_topics_set')

    yaml_path = os.path.join(pkg_share, 'launch', 'full.yaml')

    bag_dir = os.path.join(pkg_share, "..", "..", "..", "..", "my_world", "bagfiles", "dlio_eval")

    rviz_dir =  os.path.expanduser("~/dlio_ws/install/direct_lidar_inertial_odometry/share/direct_lidar_inertial_odometry/launch/dlio.rviz")

#     world_file = os.path.abspath(
#     os.path.join(pkg_share, "..", "..", "..", "..", "my_world", "1", "sonoma.sdf")
# )
    
#     world_file = os.path.abspath(
#     os.path.join(pkg_share, "..", "..", "..", "..", "my_world", "Rubicon", "rubicon.sdf")
# )

    world_file = "/home/gabriel/Desktop/dlio-benchmark-ros2/ros2_ws/src/my_world/Rubicon/rubicon.sdf"
    world_dir  = os.path.dirname(world_file)

    gazebo = ExecuteProcess(
        cmd=["gz", "sim", "-r", world_file],
        cwd=world_dir,
        output="screen"
    )


    bridge = ExecuteProcess(
        cmd=[
            "ros2", "run", "ros_gz_bridge", "parameter_bridge",
            "--ros-args", "-p", f"config_file:={yaml_path}"
        ],
        output="screen"
    )

    convert_node = Node(
        package="data_topics_set",
        executable="data_topics_set_node",
        output="screen"
    )

    dlio = ExecuteProcess(
        cmd=["ros2", "launch", "direct_lidar_inertial_odometry", "dlio.launch.py"],
        output="screen"
    )

    rviz = ExecuteProcess(
        cmd=[
            "rviz2",
            "-d",
            rviz_dir
        ],
        output="screen"
    )

    # clear_old_bag = ExecuteProcess(
    #     cmd=["rm", "-rf", bag_dir],
    #     output="screen"
    # )

    # bag_record = ExecuteProcess(
    #     cmd=[
    #         "ros2", "bag", "record",
    #         "-o", bag_dir,
    #         "/ground_truth/pose",
    #         "/dlio/odom_node/pose",
    #         "/clock"
    #     ],
    #     output="screen"
    # )

    # motion_cmd = TimerAction(
    #     period=5.0,
    #     actions=[
    #         ExecuteProcess(
    #             cmd=[
    #                 "ros2", "topic", "pub",
    #                 "/cmd_vel", "geometry_msgs/msg/Twist",
    #                 '{linear: {x: 5}, angular: {z: 0.0}}',
    #                 "--once"
    #             ]
    #         )
    #     ]
    # )

    return LaunchDescription([
        gazebo,
        bridge,
        convert_node,
        dlio,
        rviz,
        # clear_old_bag,
        # TimerAction(period=3.0, actions=[bag_record]),
        # bag_record,
        # motion_cmd,
    ])
