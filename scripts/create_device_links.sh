#!/bin/bash

echo "Starting device mapping script..."

# --- 查找并映射底盘 ---
# 假设底盘连接到 0:1.3:1.0
CHASSIS_DEV=$(ls /dev/serial/by-path/ | grep "0:1.3:1.0")
if [ ! -z "$CHASSIS_DEV" ]; then
    # 创建或更新符号链接
    ln -sf /dev/serial/by-path/$CHASSIS_DEV /tmp/myserial_temp_link
    # 将临时链接移动到最终位置，原子操作避免中断
    mv /tmp/myserial_temp_link /dev/myserial 2>/dev/null || echo "Failed to create /dev/myserial, check permissions"
    echo "Mapped chassis to /dev/myserial -> /dev/serial/by-path/$CHASSIS_DEV"
else
    echo "Warning: Chassis device (ID_PATH *0:1.3:1.0*) not found!"
fi

# --- 查找并映射雷达 ---
# 假设雷达连接到 0:1.4:1.0
LIDAR_DEV=$(ls /dev/serial/by-path/ | grep "0:1.4:1.0")
if [ ! -z "$LIDAR_DEV" ]; then
    ln -sf /dev/serial/by-path/$LIDAR_DEV /tmp/laser_ttyUSB_temp_link
    mv /tmp/laser_ttyUSB_temp_link /dev/laser_ttyUSB 2>/dev/null || echo "Failed to create /dev/laser_ttyUSB, check permissions"
    echo "Mapped lidar to /dev/laser_ttyUSB -> /dev/serial/by-path/$LIDAR_DEV"
else
    echo "Warning: Lidar device (ID_PATH *0:1.4:1.0*) not found!"
fi

echo "Device mapping script finished."