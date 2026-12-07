---
description: Pre-flight a ROS 2 launch or control script for velocity caps, timeouts, and emergency-stop wiring.
---

Run a safety pre-flight audit on the ROS 2 control node or launch file at `$ARGUMENTS`.

Verify: linear/angular velocity clamps, deadman/watchdog timeout, E-stop / zero-twist shutdown hook, `use_sim_time` consistency, and QoS reliability settings. Return **PASS** or **BLOCK** with exact line citations.
