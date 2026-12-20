# 52권 · (49권 10 실습 71과 같음) 연습용 Nav2 한꺼번에 켜기 (수업 ros2 launch navigation navigation.launch.py 흉내)
# 사용: ros2 launch navigation.launch.py [map:=지도이름] [x:=0.0 y:=0.0 yaw:=0.0]   (map 폴더의 지도, 로봇이 진짜로 놓인 자리)
# 켜는 것: 연습용 로봇, 진짜 map_server(지도 열기), map_server 켜기(lifecycle configure, activate), 연습용 Nav2
import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, TimerAction
from launch.substitutions import LaunchConfiguration

HERE = os.path.dirname(os.path.abspath(__file__))


def generate_launch_description():
    m, x, y, yaw = (LaunchConfiguration(k) for k in ("map", "x", "y", "yaw"))
    return LaunchDescription([
        DeclareLaunchArgument("map", default_value="map_01"),
        DeclareLaunchArgument("x", default_value="0.0"),
        DeclareLaunchArgument("y", default_value="0.0"),
        DeclareLaunchArgument("yaw", default_value="0.0"),
        ExecuteProcess(cmd=["python3", os.path.join(HERE, "fake_robot.py"), "--ros-args",
                            "-p", ["x:=", x], "-p", ["y:=", y], "-p", ["yaw:=", yaw]], output="screen", cwd=HERE),
        ExecuteProcess(cmd=["ros2", "run", "nav2_map_server", "map_server", "--ros-args",
                            "-p", ["yaml_filename:=", os.path.join(HERE, "map", ""), m, ".yaml"]], output="screen"),
        TimerAction(period=2.0, actions=[ExecuteProcess(
            cmd=["bash", "-c", "ros2 lifecycle set /map_server configure > /dev/null && ros2 lifecycle set /map_server activate > /dev/null"],
            output="screen")]),
        ExecuteProcess(cmd=["python3", os.path.join(HERE, "fake_nav.py")], output="screen", cwd=HERE),
    ])
