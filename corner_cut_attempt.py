max_coord = get_world_size() - 1
change_hat(Hats.Dinosaur_Hat)
apple = measure()

# -- direction helpers --

def left_of(d):
	if d == East:
		return North
	if d == North:
		return West
	if d == West:
		return South
	return East

def right_of(d):
	if d == East:
		return South
	if d == South:
		return West
	if d == West:
		return North
	return East

def opposite_of(d):
	if d == East:
		return West
	if d == West:
		return East
	if d == North:
		return South
	return North

# -- apple detection --

def apple_in_dir(d):
	# True if apple is straight ahead in direction d
	x = get_pos_x()
	y = get_pos_y()
	ax = apple[0]
	ay = apple[1]
	if d == East:
		return ay == y and ax > x
	if d == West:
		return ay == y and ax < x
	if d == North:
		return ax == x and ay > y
	if d == South:
		return ax == x and ay < y
	return False

def dist_to_apple(d):
	# How many steps to reach apple in direction d
	# Only call when apple_in_dir(d) is True
	x = get_pos_x()
	y = get_pos_y()
	ax = apple[0]
	ay = apple[1]
	if d == East:
		return ax - x
	if d == West:
		return x - ax
	if d == North:
		return ay - y
	return y - ay

def on_border(bx, by):
	if bx == 0:
		return True
	if bx == max_coord:
		return True
	if by == 0:
		return True
	if by == max_coord:
		return True
	return False

# -- movement --

def travel(d, n):
	for i in range(n):
		move(d)

def grab_apple():
	# We're standing on the apple.
	# measure() now to get NEXT apple coords
	# before we step off and eat this one.
	global apple
	apple = measure()

# -- detour logic --

def try_detour(patrol_dir):
	global apple
	inward = left_of(patrol_dir)

	# Is the apple lined up inward from here?
	if not apple_in_dir(inward):
		return

	# Skip border apples — patrol will collect them
	if on_border(apple[0], apple[1]):
		return

	# Dive inward to the apple
	steps_in = dist_to_apple(inward)
	travel(inward, steps_in)
	grab_apple()

	# Return to border, zigzagging for right-turn apples
	outward = opposite_of(inward)
	right = right_of(outward)

	for i in range(steps_in):
		# Before each outward step, check right
		if apple_in_dir(right):
			if not on_border(apple[0], apple[1]):
				side = dist_to_apple(right)
				travel(right, side)
				grab_apple()
				travel(opposite_of(right), side)
		move(outward)

# -- patrol one edge --

def patrol_edge(direction, steps):
	for i in range(steps):
		try_detour(direction)
		move(direction)
		# Did we just step on a border apple?
		x = get_pos_x()
		y = get_pos_y()
		if x == apple[0] and y == apple[1]:
			grab_apple()

# -- main loop: clockwise perimeter --

while True:
	patrol_edge(East, max_coord)   # bottom: (0,0) → (max,0)
	patrol_edge(North, max_coord)  # right:  (max,0) → (max,max)
	patrol_edge(West, max_coord)   # top:    (max,max) → (0,max)
	patrol_edge(South, max_coord)  # left:   (0,max) → (0,0)