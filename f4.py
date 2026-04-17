size = get_world_size()
apple = [None]

def move_snake(direction):
	if not move(direction):
		change_hat(Hats.Top_Hat)
		return False
	if get_entity_type() == Entities.Apple:
		apple[0] = measure()
	return True

def move_to_x(target_x):
	while get_pos_x() != target_x:
		if get_pos_x() < target_x:
			if not move_snake(East):
				return False
		else:
			if not move_snake(West):
				return False
	return True

def move_to_y(target_y):
	while get_pos_y() != target_y:
		if get_pos_y() < target_y:
			if not move_snake(North):
				return False
		else:
			if not move_snake(South):
				return False
	return True

def check_apple_x():
	if apple[0] != None:
		ax, ay = apple[0]
		if ay == get_pos_y() and ax != get_pos_x() and ax > 0 and ax < size - 1:
			return ax
	return None

def check_apple_y():
	if apple[0] != None:
		ax, ay = apple[0]
		if ax == get_pos_x() and ay != get_pos_y() and ay > 0 and ay < size - 1:
			return ay
	return None

def east_patrol():
	while get_pos_x() < size - 1:
		if not move_snake(East):
			return False
		ay = check_apple_y()
		if ay != None and ay > get_pos_y():
			if not move_to_y(ay):
				return False
			# now returning east - right turns only go south (toward y=0)
			while get_pos_x() < size - 1:
				if not move_snake(East):
					return False
				if apple[0] != None:
					ax, ay = apple[0]
					if ax == get_pos_x() and ay < get_pos_y() and ay > 0:
						if not move_to_y(ay):
							return False
	return True

def north_patrol():
	while get_pos_y() < size - 1:
		if not move_snake(North):
			return False
		ax = check_apple_x()
		if ax != None and ax < get_pos_x():
			if not move_to_x(ax):
				return False
			# returning north - right turns only go east (toward x=size-1)
			while get_pos_y() < size - 1:
				if not move_snake(North):
					return False
				if apple[0] != None:
					ax, ay = apple[0]
					if ay == get_pos_y() and ax > get_pos_x() and ax < size - 1:
						if not move_to_x(ax):
							return False
	return True

def west_patrol():
	while get_pos_x() > 0:
		if not move_snake(West):
			return False
		ay = check_apple_y()
		if ay != None and ay < get_pos_y():
			if not move_to_y(ay):
				return False
			# returning west - right turns only go north (toward y=size-1)
			while get_pos_x() > 0:
				if not move_snake(West):
					return False
				if apple[0] != None:
					ax, ay = apple[0]
					if ax == get_pos_x() and ay > get_pos_y() and ay < size - 1:
						if not move_to_y(ay):
							return False
	return True

def south_patrol():
	while get_pos_y() > 0:
		if not move_snake(South):
			return False
		ax = check_apple_x()
		if ax != None and ax > get_pos_x():
			if not move_to_x(ax):
				return False
			# returning south - right turns only go west (toward x=0)
			while get_pos_y() > 0:
				if not move_snake(South):
					return False
				if apple[0] != None:
					ax, ay = apple[0]
					if ay == get_pos_y() and ax < get_pos_x() and ax > 0:
						if not move_to_x(ax):
							return False
	return True

def dino_loop():
	apple[0] = measure()
	while True:
		if not east_patrol():
			return
		if not north_patrol():
			return
		if not west_patrol():
			return
		if not south_patrol():
			return

def create_snake():
	apple[0] = None
	change_hat(Hats.Top_Hat)
	change_hat(Hats.Dinosaur_Hat)

def dino_time():
	create_snake()
	dino_loop()
	
#dino_time()