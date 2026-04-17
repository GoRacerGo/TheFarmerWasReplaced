# maze_solver_be.py
import config
from soil_maintenance import *
from movement import *
from drones import wait_for_all
from helpers import local_size, local_max_idx

all_spawned = [[]]

def maze_check():
	if get_entity_type() == Entities.Hedge:
		solve_maze()
		return

def branch_explorer(came_from=None):
	directions = [North, East, South, West]
	while True:
		if get_entity_type() == Entities.Treasure:
			harvest()
			return
		if get_entity_type() != Entities.Hedge:
			return
		if came_from == None:
			back_dir = None
		else:
			back_dir = (came_from + 2) % 4
		open_exits = []
		for d in range(4):
			if d == back_dir:
				continue
			if can_move(directions[d]):
				open_exits.append(d)
		if len(open_exits) == 0:
			return
		if len(open_exits) >= 2 or came_from == None:
			for i in range(len(open_exits) - 1):
				d = open_exits[i]
				def branch_task(exit_dir=d):          
					if move(directions[exit_dir]):
						branch_explorer(exit_dir)
				all_spawned[0].append(spawn_drone(branch_task))
		last_d = open_exits[-1]
		move(directions[last_d])
		came_from = last_d
		
def create_maze():
	handle_tile(Entities.Bush)
	substance = local_size() * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
	if num_items(Items.Weird_Substance) < substance:
		return False
	use_item(Items.Weird_Substance, substance)
	return True
	
def spawn_corner_drones():
	drone_handles = []
	move_to(0,local_max_idx())
	drone_handles.append(spawn_drone(wait_for_maze))
	move_to(local_max_idx(),local_max_idx())
	drone_handles.append(spawn_drone(wait_for_maze))
	move_to(local_max_idx(),0)
	drone_handles.append(spawn_drone(wait_for_maze))
	move_to(0,0)
	return drone_handles
	
def wait_for_maze():
	while True:
		if get_entity_type() == Entities.Hedge:
			branch_explorer()
			break
		else:
			pass
			
def solve_maze():
	all_spawned[0] = []
	if get_entity_type() == Entities.Hedge:
		branch_explorer()
		wait_for_all(all_spawned[0])
		return
	corner_drones = spawn_corner_drones()
	if not create_maze():
		return
	branch_explorer()
	wait_for_all(corner_drones)
	wait_for_all(all_spawned[0])
	
#while num_items(Items.Gold) <= 9863168:
	solve_maze()