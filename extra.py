clear()
#while True:
	#for i in range(get_world_size()):
	#	for j in range(get_world_size()):
	#		if can_harvest():
	#			harvest()
	#		if i == 2 or i == 3:
	#				plant(Entities.Bush)
	#		if i == 4 or i == 5:
	#				if get_ground_type() != Grounds.Soil:
	#					till()
	#				plant(Entities.Carrot)
	#		move(North)
	#	move(East)

		
		
world_size = get_world_size()

row_plant = [
Entities.Pumpkin, Entities.Pumpkin, Entities.Pumpkin, Entities.Pumpkin, #Entities.Pumpkin, Entities.Pumpkin, 
Entities.Carrot, Entities.Carrot, Entities.Carrot,
Entities.Bush, Entities.Bush, Entities.Bush,
None, None, None, None, None, None, None, None, None, None
]

while True:
	for i in range(world_size):
		for j in range(world_size):
			if get_entity_type() == Entities.Dead_Pumpkin:
				plant(Entities.Pumpkin)
			if (can_harvest() #and get_entity_type() != Entities.Pumpkin#
			) or get_entity_type() == None:
				harvest()
				plant_type = row_plant[i]
				if plant_type != None:
					if (plant_type == Entities.Carrot or plant_type == Entities.Pumpkin) and get_ground_type() != Grounds.Soil:
						till()
					plant(plant_type)
			move(North)
		move(East)