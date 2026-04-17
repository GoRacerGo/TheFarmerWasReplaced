#power_management.py
import config
from soil_maintenance import handle_tile
from farming import harvest_row_worker
from drones import run_parallel_row_task
from movement import move_to
from helpers import local_size, local_y

def max_sunflower_row_worker():
	my_y = local_y()
	while True:
		row_ready = True
		for x in range(local_size()):
			move_to(x, my_y)
			if get_entity_type() != Entities.Sunflower:
				handle_tile(Entities.Sunflower)
			if get_entity_type() == Entities.Sunflower:
				petals = measure()
				if petals < 15:
					handle_tile(Entities.Sunflower)
				if petals < 15:
					row_ready = False
		if row_ready:
			return

def get_power():
	run_parallel_row_task(max_sunflower_row_worker)
	run_parallel_row_task(harvest_row_worker)
	
while num_items(Items.Power) <= 100000:
	get_power()