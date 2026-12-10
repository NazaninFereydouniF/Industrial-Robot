# 🤖 Industrial Robot Controller

> Extended OOP Python controller for an industrial robot — gripper, multi-tool head, sensors & safety.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-stable-brightgreen)

---

## ✨ What's New

Expanded the minimal `Body + Arm + weld` robot into a full system:

- 🦾 Absolute positioning, extension, height limits
- 🔄 Absolute rotation with `rotate_body_to()`
- 🖐️ Gripper + `pick()` / `place()` workflow
- 🧰 5 tools: welder, drill, sprayer, cutter, screwdriver
- 📡 Scan + obstacle detection
- 🔋 Battery, speed, diagnostics, calibration
- 🛑 Emergency stop / resume, power on / off
- ⏭️ Batch tasks via `execute_sequence()`

---

## 🚀 Quick Start

**Requirements:** Python 3.8+, no external dependencies.

```bash
git clone https://github.com/NazaninFereydouniF/Industrial-Robot.git
cd Industrial_Robot
python Industrial_Robot.py
```

---

## 💡 Usage

```python
from Industrial_Robot import IndustrialRobot

robot = IndustrialRobot("RB-Industrial-01")
robot.move_arm_to(10)
robot.pick("engine")
robot.rotate_body_right(45)
robot.place("assembly line")

robot.weld()
robot.drill(depth=5)
robot.paint(color="blue")
robot.screw(turns=8)
robot.cut()

robot.scan_environment()
robot.status()
```

**Sequence mode:**

```python
robot.execute_sequence(["open_gripper", "close_gripper", "weld"])
```

---

## 📚 API Overview

| Method | Description |
|--------|-------------|
| `rotate_body_left/right/to()` | Relative + absolute rotation |
| `move_arm_up/down/to()` | Vertical move with limits |
| `extend_arm() / retract_arm()` | Reach control |
| `pick() / place()` | Pick-and-place workflow |
| `weld() / drill() / paint()` | Main operations |
| `cut() / screw()` | Cutting, screw-driving |
| `scan_environment()` | Distance + temperature |
| `status() / run_diagnostics()` | Health report |
| `emergency_stop() / resume()` | Safety control |

---

## 🏗️ Structure

```text
industrial-robot/
├── Industrial_Robot.py  # Controller + demo
├── README.md
└── LICENSE
```

```text
IndustrialRobot
├── Body / Arm / Gripper
├── ToolHead (5 tools)
└── Sensor
```

---

## 🛡️ Safety

- Arm `min/max_height` limits, normalized 0-360° rotation
- Blocked commands when off / emergency-stopped, battery < 10% + obstacle < 20 cm alerts

---

## 🗺️ Roadmap

- [ ] CLI teleoperation + CSV logging
- [ ] Simple GUI + `pytest` tests
- [ ] ROS2 bridge for real hardware

---

## 🤝 Contributing & 📄 License

Fork → `git checkout -b feature/my-feature` → Pull Request. MIT License — see `LICENSE`.
⭐ Star us on GitHub if useful!
