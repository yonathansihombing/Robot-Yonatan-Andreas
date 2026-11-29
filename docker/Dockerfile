# Lingkungan build ROS 2 Jazzy yang reproducible (Contoh 5.2)
FROM ros:jazzy-ros-base

WORKDIR /ros2_ws
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-pytest \
    && rm -rf /var/lib/apt/lists/*

COPY ros2_ws/src ./src
RUN . /opt/ros/jazzy/setup.sh && colcon build || true
