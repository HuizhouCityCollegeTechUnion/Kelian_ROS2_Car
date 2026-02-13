from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource, AnyLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node  # ← 改用普通 Node
import os


def generate_launch_description():
    # === 1. YDLIDAR 雷达配置 ===
    share_dir = get_package_share_directory('ydlidar_ros2_driver')
    ydlidar_params = os.path.join(share_dir, 'params', 'ydlidar.yaml')  # 正确定义参数文件路径

    ydlidar_node = Node(
        package='ydlidar_ros2_driver',
        executable='ydlidar_ros2_driver_node',
        name='ydlidar_ros2_driver_node',
        output='screen',
        emulate_tty=True,
        parameters=[ydlidar_params]  # ← 使用已定义的 ydlidar_params
    )

    # === 2. Astra Pro 深度相机 ===
    astra = IncludeLaunchDescription(
        AnyLaunchDescriptionSource([
            PathJoinSubstitution([
                FindPackageShare('astra_camera'),
                'launch',
                'astra_pro.launch.xml'
            ])
        ])
    )

    # === 3. Yahboom X3 底盘 ===
    yahboom_bringup = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([
                FindPackageShare('yahboomcar_bringup'),
                'launch',
                'yahboomcar_bringup_X3_launch.py'
            ])
        ])
    )

    return LaunchDescription([
        ydlidar_node,
        astra,
        yahboom_bringup
    ])