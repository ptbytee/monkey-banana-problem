# Monkey Banana Problem (Simple Simulation)

monkey_position = "door"
box_position = "window"
monkey_on_box = False
has_banana = False

# Step 1: Monkey moves to box
if monkey_position != box_position:
    print("Monkey moves to the box.")
    monkey_position = box_position

# Step 2: Monkey pushes the box to the center (under the banana)
if box_position != "center":
    print("Monkey pushes the box to the center.")
    box_position = "center"
    monkey_position = "center"

# Step 3: Monkey climbs the box
if not monkey_on_box:
    print("Monkey climbs on the box.")
    monkey_on_box = True

# Step 4: Monkey grabs the banana
if monkey_on_box and box_position == "center":
    print("Monkey grabs the banana!")
    has_banana = True

if has_banana:
    print("Goal achieved: Monkey got the banana.")
