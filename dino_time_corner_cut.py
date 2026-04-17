from helpers import local_x, local_y, local_size, local_max_idx

size = local_size()
apple_count = [0]

CORNER_CUT_LIMIT = 4 * size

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

# ─── Corner-Cut Perimeter ───
# Walk edge, check alignment each step.
# When aligned with apple far enough into interior, cut in to grab it.
# After grabbing, head to the next wall. Next segment picks up from there.

def cut_east(target):
	base_y = local_y()
	steps = 0
	while local_x() < size - 1:
		if target != None:
			ax, ay = target
			if ax == local_x():
				# Cut north to apple
				target, ok = move_to(ax, ay, target)
				if not ok:
					return target, False
				# East to right wall
				target, ok = move_to(size - 1, local_y(), target)
				if not ok:
					return target, False
				return target, True
		target, ok = move_and_update(East, target)
		if not ok:
			return target, False
		steps += 1
	return target, True

def cut_north(target):
	base_x = local_x()
	steps = 0
	while local_y() < size - 1:
		if target != None:
			ax, ay = target
			if ay == local_y():
				# Cut west to apple
				target, ok = move_to(ax, ay, target)
				if not ok:
					return target, False
				# North to top wall
				target, ok = move_to(local_x(), size - 1, target)
				if not ok:
					return target, False
				return target, True
		target, ok = move_and_update(North, target)
		if not ok:
			return target, False
		steps += 1
	return target, True

def cut_west(target):
	base_y = local_y()
	steps = 0
	while local_x() > 0:
		if target != None:
			ax, ay = target
			if ax == local_x():
				# Cut south to apple
				target, ok = move_to(ax, ay, target)
				if not ok:
					return target, False
				# West to left wall
				target, ok = move_to(0, local_y(), target)
				if not ok:
					return target, False
				return target, True
		target, ok = move_and_update(West, target)
		if not ok:
			return target, False
		steps += 1
	return target, True

def cut_south(target):
	base_x = local_x()
	steps = 0
	while local_y() > 0:
		if target != None:
			ax, ay = target
			if ay == local_y():
				# Cut east to apple
				target, ok = move_to(ax, ay, target)
				if not ok:
					return target, False
				# South to bottom wall
				target, ok = move_to(local_x(), 0, target)
				if not ok:
					return target, False
				return target, True
		target, ok = move_and_update(South, target)
		if not ok:
			return target, False
		steps += 1
	return target, True

def corner_cut_seek(target):
	while apple_count[0] < CORNER_CUT_LIMIT:
		target, ok = cut_east(target)
		if not ok:
			return target, False
		target, ok = cut_north(target)
		if not ok:
			return target, False
		target, ok = cut_west(target)
		if not ok:
			return target, False
		target, ok = cut_south(target)
		if not ok:
			return target, False
	return target, True

# ─── Main ───

def corner_cut_test():
	apple_count[0] = 0
	change_hat(Hats.Top_Hat)
	if get_ground_type() != Grounds.Grassland:
		clear()
	change_hat(Hats.Dinosaur_Hat)
	target = measure()

	target, ok = corner_cut_seek(target)
	if not ok:
		return

corner_cut_test()