from helpers import local_x, local_y, local_size, local_max_idx

size = local_size()
mid = size // 2
apple_count = [0]
apple_detoured_pairs = [[]]

# Phase 1 ends: switch from greedy to perimeter
GREEDY_THRESHOLD = size

# Phase 2 ends: switch from perimeter seek to full patrol
# First storage column pair can be filled at this count
PATROL_THRESHOLD = 2 * (size - 2)

# ─── Movement Utilities ───

def update_if_apple(target):
	if get_entity_type() == Entities.Apple:
		apple_count[0] += 1
		return measure()
	return target

def move_and_update(direction, target):
	if not move(direction):
		change_hat(Hats.Top_Hat)
		return target, False
	return update_if_apple(target), True

def move_to(dest_x, dest_y, target):
	for dest, get_pos, fwd, bck in (
		(dest_y, local_y, North, South),
		(dest_x, local_x, East, West)):
		while get_pos() != dest:
			if get_pos() < dest:
				direction = fwd
			else:
				direction = bck
			target, ok = move_and_update(direction, target)
			if not ok:
				return target, False
	return target, True

# Try to move in preferred direction, fall back to others
# Never kills — returns False only if completely stuck
def nudge(preferred, target):
	for d in (preferred, East, West, North, South):
		if move(d):
			return update_if_apple(target), True
	return target, False

# ─── Phase 1: Greedy Apple Seeking ───

def greedy_move(target):
	if target == None:
		target = measure()
	if target == None:
		for d in (East, North, West, South):
			if move(d):
				return target, True
		return target, False

	mx, my = local_x(), local_y()
	ax, ay = target
	dx, dy = ax - mx, ay - my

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
			return target, True

	return target, False

def flush_to_edge(target):
	# Straighten tail along the bottom edge
	tail_len = apple_count[0]
	moves = 0
	while local_y() > 0 and moves < tail_len:
		if move(South):
			target = update_if_apple(target)
			moves += 1
		elif move(East):
			target = update_if_apple(target)
			moves += 1
		elif move(West):
			target = update_if_apple(target)
			moves += 1
		elif move(North):
			target = update_if_apple(target)
			moves += 1
		else:
			return target, False
	while moves < tail_len and local_x() < local_max_idx():
		if move(East):
			target = update_if_apple(target)
			moves += 1
		else:
			break
	while moves < tail_len and local_x() > 0:
		if move(West):
			target = update_if_apple(target)
			moves += 1
		else:
			break
	return target, True

def seek_apples(target):
	failures = 0
	flush_interval = size // 3
	next_flush = flush_interval
	while apple_count[0] < GREEDY_THRESHOLD:
		if apple_count[0] >= next_flush:
			target, ok = flush_to_edge(target)
			if not ok:
				return target, False
			next_flush = apple_count[0] + flush_interval
		target, moved = greedy_move(target)
		if moved:
			failures = 0
		else:
			failures += 1
			if failures >= 50:
				change_hat(Hats.Top_Hat)
				return target, False
	return target, True

# ─── Shared Patrol Utilities ───

def get_storage_level():
	return apple_count[0] // (2 * (size - 2))

def free_tail():
	stored = get_storage_level() * 2 * (size - 2)
	return apple_count[0] - stored

def apple_detour(x, apple_y, exit_dir, target):
	target, ok = move_to(x, apple_y, target)
	if not ok:
		return target, False
	return move_and_update(exit_dir, target)

def storage_detour(col, inner_y, step_dir, final_x, final_y, target):
	target, ok = move_to(col, inner_y, target)
	if not ok:
		return target, False
	target, ok = move_and_update(step_dir, target)
	if not ok:
		return target, False
	return move_to(final_x, final_y, target)

# ─── Phase 2: Safe Flush + Perimeter Seeking ───

def safe_flush(target):
	# Walk to row 0 using simple directional preference (no move_to)
	# Then trace the full perimeter to get all greedy tail onto the edges
	# Each move clears one old tail segment from behind
	stalls = 0
	limit = apple_count[0] + size

	# Head south to row 0
	while local_y() > 0:
		target, ok = nudge(South, target)
		if ok:
			stalls = 0
		else:
			stalls += 1
			if stalls > limit:
				return target, False

	# East along bottom to right wall
	while local_x() < size - 1:
		target, ok = nudge(East, target)
		if ok:
			stalls = 0
		else:
			stalls += 1
			if stalls > limit:
				return target, False

	# North up right wall to top
	while local_y() < size - 1:
		target, ok = nudge(North, target)
		if ok:
			stalls = 0
		else:
			stalls += 1
			if stalls > limit:
				return target, False

	# West along top to left wall
	while local_x() > 0:
		target, ok = nudge(West, target)
		if ok:
			stalls = 0
		else:
			stalls += 1
			if stalls > limit:
				return target, False

	# South down left wall back to (0, 0)
	while local_y() > 0:
		target, ok = nudge(South, target)
		if ok:
			stalls = 0
		else:
			stalls += 1
			if stalls > limit:
				return target, False

	return target, True

def perimeter_seek(target):
	# Walk the perimeter grabbing apples when safe to venture in
	# Same grab conditions as Phase 3 — no storage detours yet
	while apple_count[0] < PATROL_THRESHOLD:
		# Bottom row: left to right
		for x in range(size):
			target, ok = move_to(x, 0, target)
			if not ok:
				return target, False
			if target != None:
				apple_x, apple_y = target
				if apple_y <= mid and x % 2 == 1:
					if (x == apple_x and x != size - 1) or (x + 1 == apple_x and x + 1 < size):
						target, ok = apple_detour(x, apple_y, East, target)
						if not ok:
							return target, False
						continue

		# Right edge: up
		while local_y() < size - 1:
			target, ok = move_and_update(North, target)
			if not ok:
				return target, False

		# Top row: right to left
		for x in range(size - 1, -1, -1):
			target, ok = move_to(x, size - 1, target)
			if not ok:
				return target, False
			if target != None:
				apple_x, apple_y = target
				if apple_y >= mid and x % 2 == 0:
					if (x == apple_x and x != 0) or (x - 1 == apple_x and x - 1 >= 0):
						target, ok = apple_detour(x, apple_y, West, target)
						if not ok:
							return target, False
						continue

		# Left edge: down
		while local_y() > 0:
			target, ok = move_and_update(South, target)
			if not ok:
				return target, False

	return target, True

# ─── Phase 3: Full Perimeter Patrol with Storage Detours ───

def bottom_patrol(target):
	storage = get_storage_level()
	full_detour = free_tail() > 2 * size
	for x in range(size):
		target, ok = move_to(x, 0, target)
		if not ok:
			return target, False

		col_pair = (x + 1) // 2
		is_storage_col = x % 2 == 1 and x < size - 2
		should_store = is_storage_col and (col_pair <= storage or full_detour)
		should_store = should_store and (col_pair not in apple_detoured_pairs[0])

		# Check for nearby apple in this column pair
		apple_nearby = False
		inner_y = size - 2
		if target != None:
			apple_x, apple_y = target
			if apple_y <= mid and x % 2 == 1:
				if (x == apple_x and x != size - 1) or (x + 1 == apple_x and x + 1 < size):
					apple_nearby = True
					inner_y = apple_y

		# Storage takes priority — shortened to apple_y when apple is here
		if should_store:
			target, ok = storage_detour(x, inner_y, East, x + 1, 0, target)
			if not ok:
				return target, False
			continue

		# Apple grab only on non-storage columns
		if apple_nearby:
			target, ok = apple_detour(x, apple_y, East, target)
			if not ok:
				return target, False
			continue

	return target, True

def right_patrol(target):
	while local_y() < size - 1:
		target, ok = move_and_update(North, target)
		if not ok:
			return target, False
	return target, True

def top_patrol(target):
	apple_detoured_pairs[0] = []
	for x in range(size - 1, -1, -1):
		target, ok = move_to(x, size - 1, target)
		if not ok:
			return target, False
		if target != None:
			apple_x, apple_y = target
			if apple_y >= mid and x % 2 == 0:
				if (x == apple_x and x != 0) or (x - 1 == apple_x and x - 1 >= 0):
					target, ok = apple_detour(x, apple_y, West, target)
					if not ok:
						return target, False
					apple_detoured_pairs[0].append(x // 2)
					continue
	return target, True

def left_patrol(target):
	while local_y() > 0:
		target, ok = move_and_update(South, target)
		if not ok:
			return target, False
	return target, True

# ─── Main Loop ───

def dino_time():
	apple_count[0] = 0
	apple_detoured_pairs[0] = []
	change_hat(Hats.Top_Hat)
	if get_ground_type() != Grounds.Grassland:
		clear()
	change_hat(Hats.Dinosaur_Hat)
	target = measure()

	# Phase 1: Greedy apple seeking with periodic edge flushes
	target, ok = seek_apples(target)
	if not ok:
		return

	# Phase 2a: Safe flush — trace perimeter with fallbacks
	# Uses nudge() not move_to, so no oscillation in corners
	target, ok = safe_flush(target)
	if not ok:
		return

	# Phase 2b: Perimeter seeking — apple ventures between perimeter laps
	target, ok = perimeter_seek(target)
	if not ok:
		return

	# Phase 3: Full patrol with storage detours
	while True:
		for patrol in [bottom_patrol, right_patrol, top_patrol, left_patrol]:
			target, ok = patrol(target)
			if not ok:
				return

while True:
	dino_time()