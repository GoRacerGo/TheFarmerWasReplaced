#dino_time
from helpers import local_x, local_y, local_size
size = local_size()
mid = size // 2
apple_count = [0]
# Try one move; track apples and detect game over
def step(direction, apple):
	if not move(direction):
		change_hat(Hats.Top_Hat)
		return apple, False
	if get_entity_type() == Entities.Apple:
		apple_count[0] += 1
		return measure(), True
	return apple, True
# Navigate to (x, y), stepping one tile at a time
def go_to(x, y, apple):
	for destination, position, forward, backward in (
		(y, local_y, North, South),
		(x, local_x, East, West)):
		while position() != destination:
			if position() < destination:
				direction = forward
			else:
				direction = backward
			apple, ok = step(direction, apple)
			if not ok:
				return apple, False
	return apple, True
# Dive to an apple's row, then sidestep to collect it
def apple_detour(apple_y, detour_direction, apple):
	apple, ok = go_to(local_x(), apple_y, apple)
	if not ok:
		return apple, False
	return step(detour_direction, apple)
# Thread body through a storage column: dive to edge, sidestep, return
def storage_detour(storage_y, detour_direction, patrol_y, apple):
	apple, ok = go_to(local_x(), storage_y, apple)
	if not ok:
		return apple, False
	apple, ok = step(detour_direction, apple)
	if not ok:
		return apple, False
	return go_to(local_x(), patrol_y, apple)
# How many column pairs are full of stored body
def storage_level():
	return apple_count[0] // (2 * size - 4)
# Build a patrol that sweeps columns, fills storage, and grabs apples
def patrol(xs, patrol_y, storage_y, use_even_cols, storage_direction, fallback_direction):
	def column_info(x):
		if use_even_cols:
			return x // 2, x % 2 == 0
		return (x - 1) // 2, x % 2 == 1
	# Is this apple close enough and worth grabbing right now?
	def should_grab(x, apple_x, apple_y, is_storage_col):
		if not is_storage_col:
			return False
		if use_even_cols:
			in_our_half = apple_y <= patrol_y
		else:
			in_our_half = apple_y >= patrol_y
		if not in_our_half:
			return False
		# Don't grab if storage will pick it up naturally
		next_storage = (apple_count[0] + 1) // (2 * size - 2)
		if apple_x // 2 < next_storage:
			return False
		if use_even_cols:
			neighbor_x = x + 1
		else:
			neighbor_x = x - 1
		if x != apple_x and neighbor_x != apple_x:
			return False
		return True
	# Sidestep inward unless we're at the grid edge
	def grab_direction(x):
		if use_even_cols:
			at_edge = x == size - 1
		else:
			at_edge = x == 0
		if at_edge:
			return fallback_direction
		return storage_direction
	def run(apple):
		storage = storage_level()
		for x in xs:
			apple, ok = go_to(x, patrol_y, apple)
			if not ok:
				return apple, False
			col_pair, is_storage_col = column_info(x)
			# Fill storage columns that are already claimed
			if is_storage_col and col_pair < storage:
				apple, ok = storage_detour(storage_y, storage_direction, patrol_y, apple)
				if not ok:
					return apple, False
				continue
			# Grab a nearby apple if it's worth going for
			if apple != None:
				apple_x, apple_y = apple
				if should_grab(x, apple_x, apple_y, is_storage_col):
					apple, ok = apple_detour(apple_y, grab_direction(x), apple)
					if not ok:
						return apple, False
		return apple, True
	return run
def create_snake():
	change_hat(Hats.Top_Hat)
	change_hat(Hats.Dinosaur_Hat)

# Bottom sweeps left to right using even columns; top sweeps right to left using odd
bottom_patrol = patrol(range(size), mid - 1, 0, True, East, West)
top_patrol = patrol(range(size - 1, -1, -1), mid, size - 1, False, West, East)
def dino_time():
	apple_count[0] = 0
	change_hat(Hats.Top_Hat)
	if get_ground_type() != Grounds.Grassland:
		clear()
	change_hat(Hats.Dinosaur_Hat)
	apple = measure()
	while True:
		for run in (bottom_patrol, top_patrol):
			apple, ok = run(apple)
			if not ok:
				return

dino_time()