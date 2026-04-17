#hamiltonian_path.py
import config
from helpers import local_x, local_y, local_size, local_max_idx

def try_move(direction):
	if move(direction):
		return True
	else:
		change_hat(Hats.Top_Hat)
		return False

def farm_bones():
	while local_x() > 0:
		move(West)
	while local_y() > 0:
		move(South)
	change_hat(Hats.Dinosaur_Hat)
	while True:
		if num_items(Items.Cactus) < 1000:
			change_hat(Hats.Top_Hat)
			break
		for x in range(local_size()):
			if x % 2 == 0:
				while local_y() < local_max_idx():
					if not try_move(North):
						return
			else:
				while local_y() > 1:
					if not try_move(South):
						return
			if x < local_max_idx():
				if not try_move(East):
					return
		if not try_move(South):
			return
		while local_x() > 0:
			if not try_move(West):
				return
				
farm_bones()
	
		
		