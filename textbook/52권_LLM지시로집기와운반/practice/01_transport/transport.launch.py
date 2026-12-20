# 52권 · 연습용 운반 한꺼번에 켜기 (수업 vllm_navigation_transport.launch.py > navigation_transport.launch.py > automatic_pick.launch.py 흉내)
# 사용: ros2 launch transport.launch.py [map:=map_01] [x:=0.0 y:=0.0 yaw:=0.0] [old_tts:=false]
# 켜는 것: 연습용 Nav2 전부(navigation.launch.py), 연습용 automatic_pick, 운반 노드
import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

HERE = os.path.dirname(os.path.abspath(__file__))


def generate_launch_description():
    args = {k: LaunchConfiguration(k) for k in ("map", "x", "y", "yaw")}
    return LaunchDescription([
        DeclareLaunchArgument("map", default_value="map_01"),
        DeclareLaunchArgument("x", default_value="0.0"),
        DeclareLaunchArgument("y", default_value="0.0"),
        DeclareLaunchArgument("yaw", default_value="0.0"),
        DeclareLaunchArgument("old_tts", default_value="false"),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(os.path.join(HERE, "navigation.launch.py")),
                                 launch_arguments=args.items()),
        ExecuteProcess(cmd=["python3", os.path.join(HERE, "fake_pick.py")], output="screen", cwd=HERE),
        ExecuteProcess(cmd=["python3", os.path.join(HERE, "transport.py"), "--ros-args",
                            "-p", ["old_tts:=", LaunchConfiguration("old_tts")]], output="screen", cwd=HERE),
    ])
