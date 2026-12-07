---
name: ros2-engineering
description: Inspect ROS 2 graphs, diagnose QoS mismatches, and enforce safety bounds before commanding actuators.
---

# ROS 2 Robotics Engineering

1. **Inspect before commanding:** enumerate active nodes, topics, and QoS profiles before publishing any control topic.
2. **Enforce velocity and torque limits:** never publish unbounded `cmd_vel` or joint commands; confirm watchdog/deadman timeout is active.
3. **Catch silent QoS drops:** check `RELIABLE` vs `BEST_EFFORT` and `TRANSIENT_LOCAL` vs `VOLATILE` mismatches between publishers and subscribers.
