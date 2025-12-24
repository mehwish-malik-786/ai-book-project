# ROS 2 Fundamentals Tutorial

## Overview
This tutorial covers the basics of ROS 2, including nodes, topics, and URDF. By the end of this module, you will understand:
- The ROS 2 architecture
- How to create ROS 2 nodes
- How to communicate between nodes using topics
- How to define robot models using URDF

## Prerequisites
- Basic knowledge of Python
- Understanding of Linux command line
- Familiarity with basic robotics concepts

## Learning Objectives
1. Understand the fundamental concepts of ROS 2
2. Create publisher and subscriber nodes
3. Implement communication between nodes via topics
4. Define a simple robot model using URDF
5. Visualize the robot model in RViz

## Duration
2 weeks

## Topics Covered
- ROS 2 architecture and concepts
- Nodes, topics, services, and actions
- Creating publisher and subscriber nodes
- URDF (Unified Robot Description Format)
- Robot modeling and visualization

## Assessment Methods
- Practical exercises
- Code review
- Quiz on ROS 2 concepts

## Week 1: ROS 2 Basics
### Day 1-2: Introduction to ROS 2
- What is ROS 2?
- ROS 2 vs ROS 1
- Installation and setup
- Understanding the ROS 2 workspace

### Day 3-4: Nodes and Packages
- Creating a ROS 2 package
- Understanding nodes
- Running nodes
- Using ros2 run and ros2 launch

### Day 5-7: Topics and Messages
- Understanding topics
- Creating custom messages
- Publisher-subscriber pattern
- Using rclpy to create nodes

## Week 2: URDF and Robot Modeling
### Day 8-9: Introduction to URDF
- What is URDF?
- Basic URDF structure
- Link and joint definitions
- Visual and collision properties

### Day 10-11: Creating Robot Models
- Defining robot geometry
- Adding materials and colors
- Setting inertial properties
- Creating wheel joints

### Day 12-14: Visualization and Testing
- Loading URDF in RViz
- Validating URDF files
- Testing robot models in Gazebo
- Review and assessment

## Exercises
1. Create a publisher node that publishes "Hello World" messages
2. Create a subscriber node that receives and logs messages
3. Design a URDF model for a simple robot with wheels
4. Visualize your robot model in RViz

## Resources
- [ROS 2 Documentation](https://docs.ros.org/en/humble/)
- [URDF Tutorials](http://wiki.ros.org/urdf/Tutorials)
- [ROS 2 Python Client Library](https://docs.ros.org/en/humble/p/rclpy/)

## Code Examples
- publisher_node.py: Basic publisher node
- subscriber_node.py: Basic subscriber node
- simple_robot.urdf: Simple robot model definition