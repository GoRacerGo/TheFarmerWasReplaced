#soil_maintainence.py
def hydrate():
	if get_water() < 0.6: 
		use_item(Items.Water)

def enrich():
	if get_entity_type() == (Entities.Sunflower):
		use_item(Items.Fertilizer)
		
def prepare_soil():
	if get_ground_type() != Grounds.Soil:
		till()
				
def prepare_grass():
	if get_ground_type() == Grounds.Soil:
		till()
		
def try_harvest():
	if can_harvest():
		harvest()
		
def handle_tile(plant_type):
	try_harvest()
	if plant_type == None:
		prepare_grass()
		return
	if get_entity_type() != plant_type:
		prepare_soil()
		plant(plant_type)
		hydrate()
		enrich()
		