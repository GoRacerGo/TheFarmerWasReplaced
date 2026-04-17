#movement.py
import config
from helpers import local_y, local_x, local_size

def move_to(target_x, target_y):
	while local_x() != target_x:
		current_x = local_x()
		diff = target_x - current_x
		half = local_size() / 2
		if (diff > half) or (diff < -half):
			if diff > 0: 
				move(West)
			else: 
				move(East)
		else:
			if diff > 0: 
				move(East)
			else: 
				move(West)

	while local_y() != target_y:
		current_y = local_y()
		diff = target_y - current_y
		half = local_size() / 2
		if (diff > half) or (diff < -half):
			if diff > 0: 
				move(South)
			else: 
				move(North)
		else:
			if diff > 0: 
				move(North)
			else: 
				move(South)