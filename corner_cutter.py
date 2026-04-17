change_hat(Hats.The_Farmers_Remains)

change_hat(Hats.Dinosaur_Hat)
apple = measure()
move(East)
def east_patrol():
	global apple
	while get_pos_x() < get_world_size() - 1:
		move(East)
		if get_entity_type() == Entities.Apple:
			previous_apple = apple
			apple = measure()
		if get_pos_x() == apple[0] and apple[0] != get_world_size() - 1 and apple[1] != get_world_size() - 1:
			while get_pos_y() < apple[1]:
				move(North)
			previous_apple = apple
			apple = measure()
			while get_pos_x() < get_world_size() - 1:
				move(East)
				if get_pos_x() == apple[0] and apple[1] < previous_apple[1] and apple[0] != get_world_size() - 1 and apple[1] != 0:
					while get_pos_y() > apple[1]:
						move(South)
					previous_apple = apple
					apple = measure()
					while get_pos_x() < get_world_size() - 1:
						move(East)
						if get_pos_x() == apple[0] and apple[1] < previous_apple[1] and apple[0] != get_world_size() - 1 and apple[1] != 0:
							while get_pos_y() > apple[1]:
								move(South)
							previous_apple = apple
							apple = measure()
							while get_pos_x() < get_world_size() - 1:
								move(East)
def north_patrol():
	global apple
	while get_pos_y() < get_world_size() - 1:
		move(North)
		if get_entity_type() == Entities.Apple:
			previous_apple = apple
			apple = measure()
		if get_pos_y() == apple[1] and apple[0] != 0 and apple[1] != get_world_size() - 1:
			while get_pos_x() > apple[0]:
				move(West)
			previous_apple = apple
			apple = measure()
			while get_pos_y() < get_world_size() - 1:
				move(North)
				if get_pos_y() == apple[1] and apple[0] > previous_apple[0] and apple[0] != get_world_size() - 1:
					while get_pos_x() < apple[0]:
						move(East)
					previous_apple = apple
					apple = measure()
					while get_pos_y() < get_world_size() - 1:
						move(North)
						if get_pos_y() == apple[1] and apple[0] > previous_apple[0] and apple[0] != get_world_size() - 1 and apple[1] != get_world_size() - 1:
							while get_pos_x() < apple[0]:
								move(East)
							previous_apple = apple
							apple = measure()
							while get_pos_y() < get_world_size() - 1:
								move(North)
								
def west_patrol():
	global apple
	while get_pos_x() > 0:
		move(West)
		if get_entity_type() == Entities.Apple:
			previous_apple = apple
			apple = measure()
		if get_pos_x() == apple[0] and apple[0] != 0 and apple[1] != 0:
			while get_pos_y() > apple[1]:
				move(South)
			previous_apple = apple
			apple = measure()
			while get_pos_x() > 0:
				move(West)
				if get_pos_x() == apple[0] and apple[1] > previous_apple[1] and apple[0] != 0 and apple[1] != 0:
					while get_pos_y() < apple[1]:
						move(North)
					previous_apple = apple
					apple = measure()
					while get_pos_x() > 0:
						move(West)
						if get_pos_x() == apple[0] and apple[1] > previous_apple[1] and apple[0] != 0 and apple[1] != 0:
							while get_pos_y() < apple[1]:
								move(North)
							previous_apple = apple
							apple = measure()
							while get_pos_x() > 0:
								move(West)

def south_patrol():
	global apple
	while get_pos_y() > 0:
		move(South)
		if get_entity_type() == Entities.Apple:
			previous_apple = apple
			apple = measure()
		if get_pos_y() == apple[1] and apple[1] != 0 and apple[0] != 0:
			while get_pos_x() < apple[0]:
				move(East)
			previous_apple = apple
			apple = measure()
			while get_pos_y() > 0:
				move(South)
				if get_pos_y() == apple[1] and apple[0] < previous_apple[0] and apple[0] != 0 and apple[1] != 0:
					while get_pos_x() > apple[0]:
						move(West)
					previous_apple = apple
					apple = measure()
					while get_pos_y() > 0:
						move(South)
						if get_pos_y() == apple[1] and apple[0] < previous_apple[0] and apple[0] != 0 and apple[1] != 0:
							while get_pos_x() > apple[0]:
								move(West)
							previous_apple = apple
							apple = measure()
							while get_pos_y() > 0:
								move(South)				
while True:
	east_patrol()
	north_patrol()
	west_patrol()
	south_patrol()