---
name: ros2-engineering
description: Inspect ROS 2 graphs, diagnose QoS mismatches, and enforce actuation safety bounds before commanding hardware.
---

# ROS 2 Robotics Engineering

## When to Activate
- Inspecting ROS 2 node/topic/service/action graphs, debugging QoS mismatches, authoring launch/URDF/Nav2 configs, or commanding simulated/physical robots.

## Safety Gate (Fail Closed Before Any Actuation)
1. **Inspect before commanding:** enumerate live nodes (`ros2 node list`), topics (`ros2 topic list -t`), and TF frames before publishing any control message.
2. **Velocity & watchdog bounds:** never publish unbounded `geometry_msgs/Twist` (`cmd_vel`) or joint trajectories; verify hard velocity/acceleration clamps and deadman timeout (`cmd_vel` zeroing on timeout).
3. **Simulation vs hardware check:** confirm whether `use_sim_time` is active and whether a physical actuator is attached before sending motion commands.

## QoS Compatibility Matrix (Top Silent Failure Source)
- **Reliability:** `BEST_EFFORT` publisher CANNOT connect to a `RELIABLE` subscriber (silent drop!).
- **Durability:** `VOLATILE` publisher CANNOT connect to a `TRANSIENT_LOCAL` subscriber (common on `/map` and `/robot_description`).
- **History/Depth:** verify sufficient queue depth for high-rate IMU/LiDAR topics.
