# dino_time.py
from helpers import local_x, local_y, local_size

size = local_size()
mid = size // 2
apple_count = [0]
apple_detoured_pairs = [[]]

def get_storage_level():
	return apple_count[0] // (2 * (size - 2))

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
		(dest_x, local_x, East,  West),):
		while get_pos() != dest:
			if get_pos() < dest:
				direction = fwd
			else:
				direction = bck
			target, ok = move_and_update(direction, target)
			if not ok:
				return target, False
	return target, True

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

def bottom_patrol(target):
	storage = get_storage_level()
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
		col_pair = (x + 1) // 2
		if x % 2 == 1 and x < size - 2 and col_pair <= storage:
			if col_pair not in apple_detoured_pairs[0]:
				target, ok = storage_detour(x, size - 2, East, x + 1, 0, target)
				if not ok:
					return target, False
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

def create_snake():
	apple_count[0] = 0
	apple_detoured_pairs[0] = []
	change_hat(Hats.Top_Hat)
	change_hat(Hats.Dinosaur_Hat)
	
def dino_loop():
	target = measure()
	while True:
		for patrol in [bottom_patrol, right_patrol, top_patrol, left_patrol]:
			target, running = patrol(target)
			if not running:
				return
				
def dino_time():
	create_snake()
	dino_loop()
	
#dino_time()