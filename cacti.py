#cacti.py
import config
from farming import *
from drones import *
from helpers import local_x, local_y, local_max_idx

def cactus_sort_row_worker():
	my_y = local_y()
	while True:
		tap()
		swapped = False
		for x in range(local_max_idx()):
			move_to(x, my_y)
			if get_entity_type() != Entities.Cactus:
				handle_tile(Entities.Cactus)
			if measure() > measure(East):
				swap(East)
				swapped = True
		if not swapped:
			return

def cactus_sort_column_worker():
	my_x = local_x()
	while True:
		tap()
		swapped = False
		for y in range(local_max_idx()):
			move_to(my_x, y)
			if get_entity_type() != Entities.Cactus:
				handle_tile(Entities.Cactus)
			if measure() > measure(North):
				swap(North)
				swapped = True
		if not swapped:
			return
			
def manage_cacti():
	run_parallel_row_task(plant_row_worker, Entities.Cactus)
	run_parallel_row_task(cactus_sort_row_worker)
	run_parallel_column_task(cactus_sort_column_worker) 
	harvest()

#manage_cacti()