#maze_solver_wf.py
import config
from soil_maintenance import *
from movement import *
from helpers import local_size, local_max_idx

def create_maze():
	move_to(0,0)
	handle_tile(Entities.Bush)
	substance = local_size() * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)

def wall_follower():
	facing = 0
	directions = [North, East, South, West]
	while True:
		current_tile = get_entity_type()
		if current_tile not in [None, Entities.Hedge, Entities.Bush, Entities.Treasure]:
			return 
		left = (facing + 3) % 4         
		right = (facing + 1) % 4       
		back = (facing + 2) % 4
		if move(directions[left]):
			facing = left
		elif move(directions[facing]):
			pass
		elif move(directions[right]):
			facing = right
		else:
			move(directions[back])
			facing = back
		if get_entity_type() == Entities.Treasure:
			harvest()
			return 

def wait_for_maze():
	starting_substance = num_items(Items.Weird_Substance)
	while num_items(Items.Weird_Substance) == starting_substance:
		do_a_flip()
	wall_follower()
	
def solve_maze():

	move_to(0,local_max_idx())
	spawn_drone(wait_for_maze)
	
	move_to(local_max_idx(),local_max_idx())
	spawn_drone(wait_for_maze)

	move_to(local_max_idx(),0)
	spawn_drone(wait_for_maze)

	create_maze()
	wall_follower()

#while num_items(Items.Gold) <= 616448:
	create_maze()
	wall_follower()