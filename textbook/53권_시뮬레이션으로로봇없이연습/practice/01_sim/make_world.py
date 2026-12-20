# 53권 · 10 실습 112 연습용 Gazebo 세계(SDF)를 글로 만들기: 바닥, 메카넘 바퀴 로봇 study_m1, 앞쪽 벽 하나
# python3 make_world.py arena.sdf  -> arena.sdf (이미 만들어 둠). 크기는 M1 연습장의 바퀴 값(R, L)에 맞춤
R = 0.0325            # 바퀴 반지름(m)
LX, LY = 0.075, 0.066  # 가운데에서 앞뒤 바퀴, 좌우 바퀴까지(m). 더하면 0.141 (sim_lib의 L)
WALL_X = 0.6           # 벽 앞면의 x 위치(m)
WHEELS = [("front_left", LX, LY, "1 -1 0"), ("front_right", LX, -LY, "1 1 0"),
          ("back_left", -LX, LY, "1 1 0"), ("back_right", -LX, -LY, "1 -1 0")]

def wheel(name, x, y, fdir):
    return f"""
      <link name="{name}">
        <pose>{x} {y} 0 -1.5707 0 0</pose>
        <inertial><mass>0.1</mass><inertia><ixx>4e-5</ixx><iyy>4e-5</iyy><izz>4e-5</izz></inertia></inertial>
        <collision name="c"><geometry><sphere><radius>{R}</radius></sphere></geometry>
          <surface><friction><ode><mu>1.0</mu><mu2>0.0</mu2>
            <fdir1 ignition:expressed_in="chassis">{fdir}</fdir1></ode></friction></surface></collision>
        <visual name="v"><geometry><sphere><radius>{R}</radius></sphere></geometry></visual>
      </link>
      <joint name="{name}_joint" type="revolute"><parent>chassis</parent><child>{name}</child>
        <axis><xyz>0 0 1</xyz><limit><lower>-1e16</lower><upper>1e16</upper></limit></axis></joint>"""

def world():
    wheels = "".join(wheel(*w) for w in WHEELS)
    return f"""<?xml version="1.0"?>
<sdf version="1.6">
  <world name="study_arena">
    <physics name="1ms" type="ignored"><max_step_size>0.001</max_step_size><real_time_factor>1.0</real_time_factor></physics>
    <plugin filename="ignition-gazebo-physics-system" name="ignition::gazebo::systems::Physics"/>
    <plugin filename="ignition-gazebo-user-commands-system" name="ignition::gazebo::systems::UserCommands"/>
    <plugin filename="ignition-gazebo-scene-broadcaster-system" name="ignition::gazebo::systems::SceneBroadcaster"/>
    <model name="ground"><static>true</static><link name="l">
      <collision name="c"><geometry><plane><normal>0 0 1</normal><size>20 20</size></plane></geometry>
        <surface><friction><ode><mu>50</mu></ode></friction></surface></collision></link></model>
    <model name="wall"><static>true</static><pose>{WALL_X + 0.025} 0 0.1 0 0 0</pose><link name="l">
      <collision name="c"><geometry><box><size>0.05 1.0 0.2</size></box></geometry></collision>
      <visual name="v"><geometry><box><size>0.05 1.0 0.2</size></box></geometry></visual></link></model>
    <model name="study_m1">
      <pose>0 0 {R} 0 0 0</pose>
      <link name="chassis">
        <inertial><mass>2.0</mass><inertia><ixx>0.01</ixx><iyy>0.015</iyy><izz>0.02</izz></inertia></inertial>
        <collision name="c"><pose>0 0 0.03 0 0 0</pose><geometry><box><size>0.24 0.18 0.06</size></box></geometry></collision>
        <visual name="v"><pose>0 0 0.03 0 0 0</pose><geometry><box><size>0.24 0.18 0.06</size></box></geometry></visual>
      </link>{wheels}
      <plugin filename="ignition-gazebo-mecanum-drive-system" name="ignition::gazebo::systems::MecanumDrive">
        <front_left_joint>front_left_joint</front_left_joint><front_right_joint>front_right_joint</front_right_joint>
        <back_left_joint>back_left_joint</back_left_joint><back_right_joint>back_right_joint</back_right_joint>
        <wheel_separation>{2*LY}</wheel_separation><wheelbase>{2*LX}</wheelbase><wheel_radius>{R}</wheel_radius>
        <min_acceleration>-1</min_acceleration><max_acceleration>1</max_acceleration>
        <topic>/cmd_vel</topic>
      </plugin>
      <plugin filename="ignition-gazebo-odometry-publisher-system" name="ignition::gazebo::systems::OdometryPublisher">
        <odom_frame>odom</odom_frame><robot_base_frame>base_footprint</robot_base_frame>
        <odom_topic>/odom</odom_topic><odom_publish_frequency>20</odom_publish_frequency><dimensions>2</dimensions></plugin>
    </model>
  </world>
</sdf>
"""

if __name__ == "__main__":
    import sys
    open(sys.argv[1] if len(sys.argv) > 1 else "arena.sdf", "w").write(world())
