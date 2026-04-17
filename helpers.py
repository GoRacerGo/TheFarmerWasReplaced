#helpers.py
import config

def item_to_entity(item):
	if item == Items.Hay:    
		return Entities.Grass
	if item == Items.Wood:   
		return Entities.Tree
	if item == Items.Carrot: 
		return Entities.Carrot
	if item == Items.Pumpkin: 
		return Entities.Pumpkin
	if item == Items.Cactus:  
		return Entities.Cactus
	return Entities.Grass

def local_x():
	return get_pos_x() - config.x_offset

def local_y():
	return get_pos_y() - config.y_offset

def local_size():
	return config.section_size

def local_mid():
	return config.section_size // 2

def local_max_idx():
	return config.section_size - 1