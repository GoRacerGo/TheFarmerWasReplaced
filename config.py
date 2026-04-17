# config.py
world_size = get_world_size()
max_idx = world_size - 1

use_quadrants = False
x_offset = 0
y_offset = 0
section_size = get_world_size()

TARGETS = {
	Items.Hay: 1000000,
	Items.Wood: 1000000,
	Items.Carrot: 1000000,
	Items.Cactus: 1000000,
	Items.Pumpkin: 1000000,
	Items.Power: 10000,
	Items.Gold: 1000000,
	Items.Bone: 1000,
}

STATES = [
	("Charging",  [Items.Power]),
	("Balancing", [Items.Carrot, Items.Hay, Items.Wood]),
	("Solving",   [Items.Gold]),
	("Cacti",     [Items.Cactus]),
	("Dinosaurs", [Items.Bone]),
	("Pumpkins",  [Items.Pumpkin]),
]