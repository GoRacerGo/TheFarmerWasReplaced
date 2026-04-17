def move_to(target_x, target_y):
	while get_pos_x() != target_x:
		current_x = get_pos_x()
		diff = target_x - current_x
		half = get_world_size() / 2
		if (diff > half) or (diff < -half):
			if diff > 0: 
				move(West)
			else: 
				move(East)
		else:
			if diff > 0: 
				move(East)
			else: 
				move(West)

	while get_pos_y() != target_y:
		current_y = get_pos_y()
		diff = target_y - current_y
		half = get_world_size() / 2
		if (diff > half) or (diff < -half):
			if diff > 0: 
				move(South)
			else: 
				move(North)
		else:
			if diff > 0: 
				move(North)
			else: 
				move(South)
				
while num_items(Items.Hay) < 80:
	if can_harvest():
		harvest()
unlock(Unlocks.Expand)
unlock(Unlocks.Plant)
while num_items(Items.Hay) < 20:
	plant(Entities.Bush)
	move(North)
	plant(Entities.Bush)
	move(North)
	if get_entity_type != Entities.Grass:
		harvest()
	if can_harvest():
		harvest()
	if can_harvest():
		harvest()
	if can_harvest():
		harvest()
	move(North)
	if Grounds != Grounds.Grassland:
		harvest()
	move(North)
unlock(Unlocks.Speed)
while num_items(Items.Wood) < 20:
	plant(Entities.Bush)
	move(North)
	plant(Entities.Bush)
	move(North)
	if get_entity_type != Entities.Grass:
		harvest()
	if can_harvest():
		harvest()
	if can_harvest():
		harvest()
	if can_harvest():
		harvest()
	if can_harvest():
		harvest()
	if can_harvest():
		harvest()
	if can_harvest():
		harvest()
	move(North)
	if Grounds != Grounds.Grassland:
		harvest()
	move(North)
unlock(Unlocks.Expand)
while num_items(Items.Wood) < 20:
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(West)
unlock(Unlocks.Speed)

while num_items(Items.Wood) < 60:
	if can_harvest():
		harvest()
	if Grounds != Grounds.Grassland:
		harvest()
	move(North)
	if can_harvest():
		harvest()
	if Grounds != Grounds.Grassland:
		harvest()
	move(North)
	if can_harvest():
		harvest()
	if Grounds != Grounds.Grassland:
		harvest()
	move(North)
	move(East)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
unlock(Unlocks.Carrots)

def plant_carrot_field():
	if Grounds != Grounds.Grassland:
		harvest()
		if get_ground_type() == Grounds.Soil:
			till()
	move(North)
	if Grounds != Grounds.Grassland:
		harvest()
		if get_ground_type() == Grounds.Soil:
			till()
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	move(East)
	
plant_carrot_field()
while num_items(Items.Hay) < 300:	
	harvest()
	move(North)
	harvest()
	move(South)
	harvest()
	move(North)
	harvest()
	move(South)
	harvest()
	move(North)
	harvest()
	move(South)
	harvest()
	move(North)
	harvest()
	move(South)
	harvest()
	move(North)
	harvest()
	move(North)
	
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	move(East)
unlock(Unlocks.Grass)

def plant_carrot_field2():
	if Grounds != Grounds.Grassland:
		harvest()
		if get_ground_type() == Grounds.Soil:
			till()
	move(North)
	if Grounds != Grounds.Grassland:
		harvest()
		if get_ground_type() == Grounds.Soil:
			till()
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)
	move(East)
	
plant_carrot_field2()
while True:
	if num_items(Items.Wood) < 70 or num_items(Items.Carrot) < 100:
		harvest()
		move(North)
		harvest()
		move(South)
		harvest()
		move(North)
		harvest()
		move(South)
		harvest()
		move(North)
		harvest()
		move(South)
		harvest()
		move(North)
		harvest()
		move(South)
		harvest()
		move(North)
		harvest()
		move(North)
	
		if can_harvest():
			harvest()
		plant(Entities.Bush)
		move(North)
		move(East)
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
				till()
		plant(Entities.Carrot)
		move(North)
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
				till()
		plant(Entities.Carrot)
		move(North)
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
				till()
		plant(Entities.Carrot)
		move(North)
		move(East)
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Carrot)
		move(North)
		if can_harvest():
			harvest()
		plant(Entities.Bush)
		move(North)
		if can_harvest():
			harvest()
		plant(Entities.Bush)
		move(North)
		move(East)

	break
unlock(Unlocks.Trees)


def plant_trees2():
	plant(Entities.Tree)
	move(North)
	if Grounds != Grounds.Grassland:
		harvest()
		if get_ground_type() == Grounds.Soil:
			till()
	move(North)
	plant(Entities.Tree)
	move(North)
	move(East)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	if Grounds != Grounds.Grassland:
		harvest()
		if get_ground_type() == Grounds.Soil:
			till()
	move(North)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	move(East)
	plant(Entities.Tree)
	move(North)
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	move(North)
	plant(Entities.Tree)
	move(North)
	move(East)
	move(North)
	
plant_trees2()
while True: 
	if num_items(Items.Wood) < 30 or num_items(Items.Carrot) < 20 or num_items(Items.Hay) < 300:
		harvest()
		move(East)
		harvest()
		move(West)
		harvest()
		move(East)
		harvest()
		move(West)
		harvest()
		move(East)
		harvest()
		move(West)
		harvest()
		move(East)
		harvest()
		move(West)
		harvest()
		move(East)
		harvest()
		move(West)
	
		move_to(0,2)
		if can_harvest():
			harvest()
		plant(Entities.Tree)
		move_to(1,2)
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Carrot)
		move_to(2,2)
		if can_harvest():
			harvest()
		plant(Entities.Tree)
		move_to(2,1)
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Carrot)
		move_to(2,0)
		if can_harvest():
			harvest()
		plant(Entities.Tree)
		move_to(1,0)
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Carrot)
		move_to(0,0)
		if can_harvest():
			harvest()
		plant(Entities.Tree)
	break
unlock(Unlocks.Trees)
unlock(Unlocks.Expand)
do_a_flip()