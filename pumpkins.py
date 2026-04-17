#pumpkins.py 
import config
from movement import move_to
from drones import *
from farming import handle_tile
from helpers import local_y, local_size, local_max_idx

def pk_row_worker(start_pumpkins):
	my_y = local_y()
	first = -1
	last = -2
	while num_items(Items.Pumpkin) <= start_pumpkins:
		for x in range(local_size()):
			if num_items(Items.Pumpkin) > start_pumpkins:
				return
			move_to(x, my_y)
			if get_entity_type() != Entities.Pumpkin:
				if num_items(Items.Pumpkin) <= start_pumpkins:
					tap()
					handle_tile(Entities.Pumpkin)
				else:
					return
			if x == 0:
				first = measure()
			elif x == local_max_idx():
				last = measure()
			
		if first == last and first != None and first > 0:
			harvest()
			return

def manage_pumpkins():
	while True:
		start_pumpkins = num_items(Items.Pumpkin)
		run_parallel_row_task(pk_row_worker, start_pumpkins)
		if num_items(Items.Pumpkin) > start_pumpkins:   
			return True
			
#while num_items(Items.Pumpkin) <= 2000000000:
	manage_pumpkins()