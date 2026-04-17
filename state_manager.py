#state_manager.py
import config
from power_management import get_power
from maze_solver_be import solve_maze, maze_check
from cacti import manage_cacti
from pumpkins import manage_pumpkins
from farming import farm
from dino_time_hybrid import dino_time
from tap_tap_loot import tap_tap_loot

STATE_ACTIONS = {
	"Charging":  get_power,
	"Balancing": farm,
	"Solving":   solve_maze,
	"Cacti":     manage_cacti,
	"Dinosaurs": dino_time,
	"Pumpkins":  manage_pumpkins,
}

last_state = None
current_state = None
default_index = [0]
CYCLING_STATES = ["Balancing","Cacti",
"Pumpkins"]

def random_elem(list):
	index = random() * len(list) // 1
	return list[index]

#for s in config.STATES:
#	if s[0] != "Charging":
#		CYCLING_STATES.append(s)
		
def determine_state():
	for state, items in config.STATES:
		for item in items:
			if num_items(item) < config.TARGETS[item]:
				if state == "Charging":
					if num_items(Items.Carrot) < 10000: 
						return "Balancing"
				return state
	index = random() * len(CYCLING_STATES) // 1
	return random_elem(CYCLING_STATES)
	
def get_state():
	global current_state
	if current_state == None:
		current_state = determine_state()
	return current_state

def clear_state():
	global current_state
	current_state = None

def print_state():
	global last_state
	state = get_state()

	if state != last_state:
		print("→ State changed to: " + state)
		last_state = state

def execute_state():
	change_hat(Hats.The_Farmers_Remains)
	maze_check()
	state = get_state()
	print_state()
	STATE_ACTIONS[state]()
	clear_state()
	
