#farming.py
import config
from movement import *  
from soil_maintenance import *
from drones import *
from helpers import item_to_entity, local_size

def plant_row_worker(target_plant):
	my_y = local_y()
	for x in range(local_size()):
		move_to(x, my_y)
		tap()
		handle_tile(target_plant)
		
def dynamic_plant_row_worker(plant_strategy):
	my_y = local_y()
	for x in range(local_size()):
		move_to(x, my_y)
		entity = plant_strategy(x, my_y)
		tap()
		handle_tile(entity)		
		
def harvest_row_worker():
	my_y = local_y()
	for x in range(local_size()):
		move_to(x, my_y)
		tap()
		harvest()
			
def what_to_plant(x,y):
	lowest_ratio = 1.0 
	best_item = Items.Carrot
	for item in config.TARGETS:
		if item in (Items.Cactus, Items.Power, 
		Items.Pumpkin, Items.Gold, Items.Bone):
			continue
		target_amount = config.TARGETS[item]
		current_amount = num_items(item)
		ratio = current_amount / target_amount
		if ratio < lowest_ratio:
			lowest_ratio = ratio
			best_item = item
	target_entity = item_to_entity(best_item)
	if target_entity == Entities.Tree:
		if (x + y) % 2 == 0:
			return Entities.Tree
		else:
			return Entities.Bush	
	return target_entity

def farm():
	run_parallel_row_task(dynamic_plant_row_worker, what_to_plant)
