#!/usr/bin/env python3
"""Iki turtlesim kaplumbagasini ayri namespace'lerde (kt1, kt2) baslatir
ve her birine daire_param dugumunu farkli parametrelerle bagarlar.

- Hizlar komut satiri argumanlarindan gelir: hiz1 (kt1), hiz2 (kt2).
- Bonus: lineer_hiz degeri config/daire_params.yaml dosyasindan okunur.
  acisal_hiz ise argumanla gelir ve YAML'deki degeri ezer
  (gercek projelerdeki 'YAML varsayilan + CLI override' deseni).

Kullanim:
  ros2 launch launch_py iki_kaplumbaga.launch.py
  ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.5 hiz2:=3.0
"""

import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'daire_params.yaml',
    )

    hiz1_arg = DeclareLaunchArgument(
        'hiz1', default_value='1.0',
        description='kt1 kaplumbagasinin acisal hizi (rad/s)',
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2', default_value='2.0',
        description='kt2 kaplumbagasinin acisal hizi (rad/s)',
    )

    # --- kt1 ---
    sim_kt1 = Node(
        package='turtlesim', executable='turtlesim_node',
        namespace='kt1', name='sim',
    )
    daire_kt1 = Node(
        package='launch_py', executable='daire_param',
        namespace='kt1', name='daire_param',
        parameters=[
            config,  # bonus: lineer_hiz YAML'den
            {'acisal_hiz': ParameterValue(
                LaunchConfiguration('hiz1'), value_type=float)},
        ],
    )

    # --- kt2 ---
    sim_kt2 = Node(
        package='turtlesim', executable='turtlesim_node',
        namespace='kt2', name='sim',
    )
    daire_kt2 = Node(
        package='launch_py', executable='daire_param',
        namespace='kt2', name='daire_param',
        parameters=[
            config,
            {'acisal_hiz': ParameterValue(
                LaunchConfiguration('hiz2'), value_type=float)},
        ],
    )

    return LaunchDescription([
        hiz1_arg, hiz2_arg,
        sim_kt1, daire_kt1,
        sim_kt2, daire_kt2,
    ])
