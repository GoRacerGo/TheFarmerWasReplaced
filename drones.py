#drones.py
import config
from movement import *
from helpers import local_size

def wait_for_all(drones):
	for drone in drones:
		if drone != None:
			wait_for(drone)
			
def run_parallel_task(positions, worker_func, arg=None):
	drone_handles = []
	for x, y in positions:
		move_to(x, y)
		if num_drones() < max_drones():
			if arg != None:
				def task(a=arg):
					worker_func(a)
			else:
				def task():
					worker_func()
			drone_handles.append(spawn_drone(task))
		else:
			if arg != None:
				worker_func(arg)
			else:
				worker_func()
	if drone_handles:
		wait_for_all(drone_handles)

def run_parallel_row_task(worker_func, arg=None):
	positions = []
	for y in range(local_size()):
		positions.append((0, y))
	run_parallel_task(positions, worker_func, arg)

def run_parallel_column_task(worker_func, arg=None):
	positions = []
	for x in range(local_size()):
		positions.append((x, 0))
	run_parallel_task(positions, worker_func, arg)