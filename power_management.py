#power_management.py
import config
from soil_maintenance import handle_tile
from farming import harvest_row_worker
from drones import run_parallel_row_task
from movement import move_to
from helpers import local_size, local_y

def max_sunflower_row_worker():
	my_y = local_y()
	size = local_size()
	
	# 1. Initialize the list with every X coordinate in the row
	todo_list = []
	for i in range(size):
		todo_list.append(i)

	# 2. Keep cycling ONLY through the coordinates that aren't perfect yet
	while len(todo_list) > 0:
		tap()
		remaining_tiles = [] # A fresh list for the next pass
		
		for x in todo_list:
			move_to(x, my_y)
			
			# Ensure it's a sunflower
			if get_entity_type() != Entities.Sunflower:
				handle_tile(Entities.Sunflower)
			
			# Check the petals
			if measure() < 15:
				handle_tile(Entities.Sunflower)
				# Re-check immediately after replacing to save a full loop trip
				if measure() < 15:
					remaining_tiles.append(x)
			# If it IS 15, we just don't add it to remaining_tiles (we "forget" it)
		
		# Update our list to only include the tiles that still need work
		todo_list = remaining_tiles

def get_power():
	run_parallel_row_task(max_sunflower_row_worker)
	run_parallel_row_task(harvest_row_worker)
	
#while num_items(Items.Power) <= 100000:
	#get_power()