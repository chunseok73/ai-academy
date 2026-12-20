# 53권 · 10 실습 112 연습용 Gazebo 켜기: 물리 시뮬레이터(화면 없이) + ROS 2와 Gazebo를 잇는 다리(bridge)
# 켜기:  ros2 launch gazebo.launch.py          화면도 보려면:  ros2 launch gazebo.launch.py gui:=true
from pathlib import Path

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

WORLD = str(Path(__file__).resolve().with_name("arena.sdf"))


def generate_launch_description():
    gui = LaunchConfiguration("gui")
    return LaunchDescription([
        DeclareLaunchArgument("gui", default_value="false"),
        # -s 서버만(화면 없음), -r 켜자마자 시간 흐르기 시작, -v 1 오류만 보이기
        ExecuteProcess(cmd=["ign", "gazebo", "-s", "-r", "-v", "1", WORLD], condition=UnlessCondition(gui)),
        ExecuteProcess(cmd=["ign", "gazebo", "-r", "-v", "1", WORLD], condition=IfCondition(gui)),
        # 다리: ROS의 /cmd_vel(Twist) -> Gazebo,  Gazebo의 /odom(Odometry) -> ROS
        #   ]는 ROS에서 Gazebo로, [는 Gazebo에서 ROS로, @ 뒤는 ROS 메시지 타입과 Gazebo 메시지 타입
        Node(package="ros_gz_bridge", executable="parameter_bridge", name="bridge",
             arguments=["/cmd_vel@geometry_msgs/msg/Twist]ignition.msgs.Twist",
                        "/odom@nav_msgs/msg/Odometry[ignition.msgs.Odometry"]),
    ])
