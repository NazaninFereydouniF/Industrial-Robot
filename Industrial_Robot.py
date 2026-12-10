class IndustrialRobot:
    #Extended industrial robot with diverse capabilities: body rotation, arm movement, gripper, welding, drilling, spray painting, screwing, cutting, sensors, and safety management.
    
    def __init__(self, name="RB-1"):
        self.name = name
        self.body = Body()
        self.arm = Arm()
        self.gripper = Gripper()
        self.sensor = Sensor()
        self.tool = ToolHead()
        self.speed = 50  # percent, 1 to 100
        self.battery = 100
        self.is_on = True
        self.emergency_stopped = False

    #Body control
    def rotate_body_left(self, degrees=10):
        self._check_ready()
        self.body.rotate_left(degrees)
        self._consume_battery(0.5)

    def rotate_body_right(self, degrees=10):
        self._check_ready()
        self.body.rotate_right(degrees)
        self._consume_battery(0.5)

    def rotate_body_to(self, angle):
        #Rotate to an absolute angle (e.g. 0 to 360).
        self._check_ready()
        self.body.rotate_to(angle)
        self._consume_battery(1)

    #Arm control
    def move_arm_up(self, distance=1):
        self._check_ready()
        self.arm.move_up(distance)
        self._consume_battery(0.3)

    def move_arm_down(self, distance=1):
        self._check_ready()
        self.arm.move_down(distance)
        self._consume_battery(0.3)

    def move_arm_to(self, position):
        self._check_ready()
        self.arm.move_to(position)
        self._consume_battery(0.5)

    def extend_arm(self, distance=5):
        self._check_ready()
        self.arm.extend(distance)

    def retract_arm(self, distance=5):
        self._check_ready()
        self.arm.retract(distance)

    #Gripper
    def open_gripper(self):
        self._check_ready()
        self.gripper.open()

    def close_gripper(self):
        self._check_ready()
        self.gripper.close()

    def pick(self, object_name="part"):
        self._check_ready()
        print(f"Picking up {object_name}...")
        self.move_arm_down(2)
        self.close_gripper()
        self.move_arm_up(2)
        print(f"{object_name} picked up successfully.")

    def place(self, location="table"):
        self._check_ready()
        print(f"Placing object on {location}...")
        self.move_arm_down(2)
        self.open_gripper()
        self.move_arm_up(2)
        print(f"Object placed on {location}.")

    #Tools
    def weld(self):
        self._check_ready()
        self.tool.select("welder")
        self.arm.weld()

    def drill(self, depth=3):
        self._check_ready()
        self.tool.select("drill")
        print(f"Drilling {depth} cm deep...")
        self._consume_battery(2)

    def paint(self, color="red"):
        self._check_ready()
        self.tool.select("sprayer")
        print(f"Spray painting with {color} color...")
        self._consume_battery(1.5)

    def cut(self):
        self._check_ready()
        self.tool.select("cutter")
        print("Cutting material...")

    def screw(self, turns=5):
        self._check_ready()
        self.tool.select("screwdriver")
        print(f"Tightening screw with {turns} turns...")

    #Sensors and intelligence
    def scan_environment(self):
        self._check_ready()
        return self.sensor.scan()

    def detect_obstacle(self):
        dist = self.sensor.get_distance()
        if dist < 20:
            print(f"Warning: Obstacle detected at {dist} cm! Stopping...")
            return True
        print(f"Path is clear. Nearest object: {dist} cm")
        return False

    def calibrate(self):
        print("Calibrating robot...")
        self.body.rotation = 0
        self.arm.position = 0
        print("Calibration complete. Position reset to zero.")

    #Robot management
    def set_speed(self, speed):
        if 1 <= speed <= 100:
            self.speed = speed
            print(f"Speed set to {speed}%")
        else:
            print("Speed must be between 1 and 100!")

    def status(self):
        print(f"\n--- Status of {self.name} ---")
        print(f"Power: {'ON' if self.is_on else 'OFF'}")
        print(f"Battery: {self.battery:.1f}%")
        print(f"Speed: {self.speed}%")
        print(f"Body angle: {self.body.rotation} degrees")
        print(f"Arm height: {self.arm.position} cm")
        print(f"Arm extension: {self.arm.extension} cm")
        print(f"Gripper: {self.gripper.state}")
        print(f"Active tool: {self.tool.active_tool}")
        print(f"Temperature: {self.sensor.temperature} C")
        print("--------------------------\n")

    def run_diagnostics(self):
        print("Running self-diagnostics...")
        checks = {"Body motor": "OK", "Arm motor": "OK", "Gripper": "OK", "Sensor": "OK" if self.sensor.is_working else "FAIL", "Battery": "LOW" if self.battery < 20 else "OK"}
        for part, result in checks.items():
            print(f"  {part}: {result}")
        print("Diagnostics finished.")

    def charge(self):
        print("Charging...")
        self.battery = 100
        print("Battery fully charged.")

    def emergency_stop(self):
        self.emergency_stopped = True
        print("EMERGENCY STOP ACTIVATED!")

    def resume(self):
        self.emergency_stopped = False
        print("Robot resumed.")

    def power_off(self):
        self.is_on = False
        print("Robot powered off.")

    def power_on(self):
        self.is_on = True
        self.emergency_stopped = False
        print("Robot powered on.")

    def execute_sequence(self, tasks):
        #Execute a sequence of commands, e.g. ['pick', 'rotate_body_right', 'place', 'weld']
        print(f"Executing sequence of {len(tasks)} tasks...")
        for task in tasks:
            if hasattr(self, task):
                getattr(self, task)()
            else:
                print(f"Unknown task: {task}")
        print("Sequence finished.")

    #Internal helpers
    def _check_ready(self):
        if not self.is_on:
            raise RuntimeError("Robot is powered off!")
        if self.emergency_stopped:
            raise RuntimeError("Emergency stop is active! Call resume().")

    def _consume_battery(self, amount):
        self.battery = max(0, self.battery - amount)
        if self.battery < 10:
            print(f"Warning: Low battery: {self.battery:.1f}%")

class Body:
    def __init__(self):
        self.rotation = 0

    def rotate_left(self, degrees=10):
        self.rotation -= degrees
        print(f"Rotating body {degrees} degrees to the left...")

    def rotate_right(self, degrees=10):
        self.rotation += degrees
        print(f"Rotating body {degrees} degrees to the right...")

    def rotate_to(self, angle):
        #Normalize angle between 0 and 360
        angle = angle % 360
        print(f"Rotating body from {self.rotation} degrees to {angle} degrees...")
        self.rotation = angle

class Arm:
    def __init__(self):
        self.position = 0  #height
        self.extension = 10  #arm length
        self.max_height = 100
        self.min_height = 0

    def move_up(self, distance=1):
        if self.position + distance > self.max_height:
            print(f"Cannot move up! Max height is {self.max_height} cm.")
            return
        self.position += distance
        print(f"Moving arm {distance} cm up...")

    def move_down(self, distance=1):
        if self.position - distance < self.min_height:
            print(f"Cannot move down! Min height is {self.min_height} cm.")
            return
        self.position -= distance
        print(f"Moving arm {distance} cm down...")

    def move_to(self, position):
        if not (self.min_height <= position <= self.max_height):
            print(f"Position must be between {self.min_height} and {self.max_height}!")
            return
        print(f"Moving arm from {self.position} cm to {position} cm...")
        self.position = position

    def extend(self, distance=5):
        self.extension += distance
        print(f"Extending arm {distance} cm. Now: {self.extension} cm")

    def retract(self, distance=5):
        self.extension = max(0, self.extension - distance)
        print(f"Retracting arm {distance} cm. Now: {self.extension} cm")

    def weld(self):
        print("Welding...")

class Gripper:
    def __init__(self):
        self.state = "open"
        self.holding = None

    def open(self):
        self.state = "open"
        self.holding = None
        print("Opening gripper...")

    def close(self):
        self.state = "closed"
        print("Closing gripper...")

    def grip(self, obj):
        self.close()
        self.holding = obj
        print(f"Gripping {obj}...")

class ToolHead:
    def __init__(self):
        self.active_tool = "welder"
        self.available_tools = ["welder", "drill", "sprayer", "cutter", "screwdriver"]

    def select(self, tool_name):
        if tool_name in self.available_tools:
            self.active_tool = tool_name
            print(f"Tool changed to: {tool_name}")
        else:
            print(f"Tool {tool_name} not available!")

class Sensor:
    def __init__(self):
        import random
        self._random = random
        self.temperature = 36.5
        self.is_working = True

    def scan(self):
        print("Scanning environment...")
        data = {"distance_cm": self.get_distance(), "temperature": self.temperature, "obstacle": False}
        print(f"Scan result: {data}")
        return data

    def get_distance(self):
        return self._random.randint(5, 200)

#Usage example
if __name__ == "__main__":
    robot = IndustrialRobot("RB-Industrial-01")

    robot.status()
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
    robot.detect_obstacle()
    robot.execute_sequence(["open_gripper", "close_gripper", "weld"])
    robot.run_diagnostics()
    robot.status()
