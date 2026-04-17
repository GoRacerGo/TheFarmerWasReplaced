from helpers import local_x, local_y, local_size, local_max_idx

size = local_size()
mid = size // 2
apple_count = [0]

# Switch from greedy to patrol when tail reaches this length
GREEDY_THRESHOLD = size * 2

# Segments stored per column pair (down the column and back up)
STORED_PER_PAIR = 2 * size - 4

# ─── Movement Utilities ───

def step(direction, apple):
	# Patrol-phase step: blocked move = tail collision, end the run
	if not move(direction):
		change_hat(Hats.Top_Hat)
		return apple, False
	if get_entity_type() == Entities.Apple:
		apple_count[0] += 1
		return measure(), True
	return apple, True

def go_to(x, y, apple):
	# Navigate to (x, y) one tile at a time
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

# ─── Phase 1: Greedy Apple Seeking ───

def greedy_move(apple):
	# One greedy step toward apple target
	# Uses move() directly so a blocked direction just tries the next one
	if apple == None:
		apple = measure()
	if apple == None:
		for d in (East, North, West, South):
			if move(d):
				return apple, True
		return apple, False

	mx, my = local_x(), local_y()
	ax, ay = apple
	dx, dy = ax - mx, ay - my

	# Build direction priority: toward apple first, then fallbacks
	dirs = []
	if abs(dx) >= abs(dy):
		if dx > 0: 
			dirs.append(East)
		elif dx < 0: 
			dirs.append(West)
		if dy > 0: 
			dirs.append(North)
		elif dy < 0: 
			dirs.append(South)
	else:
		if dy > 0: 
			dirs.append(North)
		elif dy < 0: 
			dirs.append(South)
		if dx > 0: 
			dirs.append(East)
		elif dx < 0: 
			dirs.append(West)
	for d in (East, West, North, South):
		if d not in dirs:
			dirs.append(d)

	for d in dirs:
		if move(d):
			if get_entity_type() == Entities.Apple:
				apple_count[0] += 1
				return measure(), True
			return apple, True

	return apple, False

def seek_apples(apple):
	# Greedy-chase apples until apple_count reaches GREEDY_THRESHOLD
	failures = 0
	while apple_count[0] < GREEDY_THRESHOLD:
		apple, moved = greedy_move(apple)
		if moved:
			failures = 0
		else:
			failures += 1
			if failures >= 50:
				# Completely stuck, bail out and restart
				change_hat(Hats.Top_Hat)
				return apple, False
	return apple, True

# ─── Patrol Utilities ───

def apple_detour(apple_y, detour_dir, apple):
	# Dive to an apple's row, then sidestep to collect it
	apple, ok = go_to(local_x(), apple_y, apple)
	if not ok:
		return apple, False
	return step(detour_dir, apple)

def storage_detour(storage_y, detour_dir, patrol_y, apple):
	# Thread body through a storage column: dive to edge, sidestep, return
	apple, ok = go_to(local_x(), storage_y, apple)
	if not ok:
		return apple, False
	apple, ok = step(detour_dir, apple)
	if not ok:
		return apple, False
	return go_to(local_x(), patrol_y, apple)

def storage_level():
	# How many column pairs are full of stored body
	if STORED_PER_PAIR <= 0:
		return 0
	return apple_count[0] // STORED_PER_PAIR

def free_tail():
	# Tail segments NOT tucked into storage columns (the dangerous ones)
	if STORED_PER_PAIR <= 0:
		return apple_count[0]
	return apple_count[0] - storage_level() * STORED_PER_PAIR

# ─── Patrol Definition ───

def patrol(xs, patrol_y, storage_y, use_even_cols, storage_dir, fallback_dir):
	def column_info(x):
		if use_even_cols:
			return x // 2, x % 2 == 0
		return (x - 1) // 2, x % 2 == 1

	def should_grab(x, apple_x, apple_y, is_storage_col):
		if not is_storage_col:
			return False
		if use_even_cols:
			in_our_half = apple_y <= patrol_y
		else:
			in_our_half = apple_y >= patrol_y
		if not in_our_half:
			return False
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

	def grab_direction(x):
		if use_even_cols:
			at_edge = x == size - 1
		else:
			at_edge = x == 0
		if at_edge:
			return fallback_dir
		return storage_dir

	def run(apple, start_x=None):
		storage = storage_level()
		full_detour = free_tail() > 2 * size

		started = (start_x == None)
		for x in xs:
			if not started:
				# Skip columns until we reach our entry point
				if use_even_cols:
					started = x >= start_x
				else:
					started = x <= start_x
				if not started:
					continue

			apple, ok = go_to(x, patrol_y, apple)
			if not ok:
				return apple, False

			col_pair, is_storage_col = column_info(x)

			# Detour if column is claimed by storage OR free tail is too long
			if is_storage_col and (col_pair < storage or full_detour):
				apple, ok = storage_detour(storage_y, storage_dir, patrol_y, apple)
				if not ok:
					return apple, False
				continue

			# Opportunistic apple grab if nearby and worth it
			if apple != None:
				apple_x, apple_y = apple
				if should_grab(x, apple_x, apple_y, is_storage_col):
					apple, ok = apple_detour(apple_y, grab_direction(x), apple)
					if not ok:
						return apple, False

		return apple, True

	return run

# Bottom sweeps left→right using even columns for storage
bottom_patrol = patrol(range(size), mid - 1, 0, True, East, West)
# Top sweeps right→left using odd columns for storage
top_patrol = patrol(range(size - 1, -1, -1), mid, size - 1, False, West, East)

# ─── Transition & Entry Point Selection ───

def pick_patrol_entry():
	# Pick the patrol whose row is closer, sending head away from old tail
	my = local_y()
	mx = local_x()
	if my <= mid:
		return bottom_patrol, top_patrol, mx
	else:
		return top_patrol, bottom_patrol, mx

# ─── Main Loop ───

def dino_time():
	apple_count[0] = 0
	change_hat(Hats.Top_Hat)
	if get_ground_type() != Grounds.Grassland:
		clear()
	change_hat(Hats.Dinosaur_Hat)
	apple = measure()

	# Phase 1: Greedy apple seeking (fast, short tail = safe)
	apple, ok = seek_apples(apple)
	if not ok:
		return

	# Phase 2: Transition — join the nearest patrol mid-sweep
	first, second, start_x = pick_patrol_entry()
	apple, ok = first(apple, start_x)
	if not ok:
		return

	# Phase 3: Continuous patrol with self-regulating storage detours
	# As free_tail grows, more columns get full detours automatically
	while True:
		apple, ok = second(apple)
		if not ok:
			return
		apple, ok = first(apple)
		if not ok:
			return

while True:
	dino_time()