# Quickstart Guide: AI Robotics Modules

## Prerequisites

Before starting with the AI Robotics Modules, ensure you have the following installed:

- Ubuntu 22.04 LTS (recommended) or a compatible Linux distribution
- ROS 2 Humble Hawksbill installed with desktop packages
- Gazebo Garden
- Unity 2022 LTS (Personal or Plus license)
- NVIDIA Isaac ROS packages (if using NVIDIA hardware)
- Python 3.10+ and pip
- Git for version control

## Setting Up the Development Environment

### 1. Install ROS 2 Humble Hawksbill

Follow the official installation guide:
```bash
# Add the ROS 2 GPG key
sudo apt update && sudo apt install -y curl gnupg lsb-release
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg

# Add the repository to your sources list
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# Install ROS 2 packages
sudo apt update
sudo apt install ros-humble-desktop ros-humble-ros-base
sudo apt install python3-rosdep2 python3-rosinstall python3-rosinstall-generator python3-wstool build-essential
```

### 2. Install Gazebo Garden

```bash
# Add Gazebo's package repository
sudo apt install software-properties-common lsb-release
sudo add-apt-repository "deb http://packages.osrfoundation.org/gazebo/ubuntu-stable $(lsb_release -cs) main"
sudo apt-get update

# Install Gazebo Garden
sudo apt-get install gazebo
```

### 3. Install Unity 2022 LTS

1. Download Unity Hub from the Unity website
2. Install Unity Hub
3. Through Unity Hub, install Unity 2022 LTS version
4. Install the Universal Render Pipeline (URP) package for better performance

### 4. Install NVIDIA Isaac ROS (if applicable)

Follow the installation guide on the NVIDIA developer website for Isaac ROS packages.

## Getting Started with the Modules

### Week 1-2: ROS 2 Basics + Python Integration

1. Create a new ROS 2 workspace:
```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
colcon build --packages-select
source install/setup.bash
```

2. Create your first ROS 2 package:
```bash
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python my_robot_tutorials
```

3. Follow the ROS 2 fundamentals module content to create publisher and subscriber nodes.

### Week 3-4: Gazebo Simulations + Unity Rendering

1. Launch Gazebo with a sample world:
```bash
gazebo --verbose worlds/empty.world
```

2. Create URDF models and spawn them in Gazebo.

3. Set up ROS 2 to Unity communication using rosbridge_suite.

### Week 5-6: NVIDIA Isaac Advanced Perception + Nav2 Path Planning

1. Install Nav2 packages:
```bash
sudo apt install ros-humble-navigation2 ros-humble-nav2-bringup
```

2. Follow the perception and navigation tutorials using Isaac ROS packages.

### Week 7-8: Vision-Language-Action Integration

1. Set up speech recognition with Whisper integration
2. Connect language models with ROS actions
3. Create a complete VLA pipeline

### Week 9-10: Capstone Project

1. Integrate all learned concepts into a humanoid robot project
2. Present your project to peers and instructors

## Useful Commands

- Source ROS 2 environment: `source /opt/ros/humble/setup.bash`
- Build workspace: `cd ~/ros2_ws && colcon build`
- Run a node: `ros2 run <package_name> <node_name>`
- List topics: `ros2 topic list`
- Check ROS 2 status: `ros2 doctor`

## Troubleshooting

### Common Issues:

1. **ROS 2 not found**: Ensure you've sourced the setup.bash file in your current terminal session.
2. **Gazebo won't launch**: Check if you have the required graphics drivers installed.
3. **Python import errors**: Ensure you're using the correct Python environment with ROS 2 packages installed.

For additional support, refer to the official documentation for each technology or contact the course instructor.