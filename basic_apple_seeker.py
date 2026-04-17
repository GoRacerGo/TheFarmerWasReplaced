#basic_apple_seeker.py
import config
from helpers import local_x, local_y, local_size, local_max_idx

def do_spacing_pass(tail_length):
	moves_made = 0
	while moves_made < tail_length:
		x = local_x()

		moved = False
		if x % 2 == 0:
			if local_y() < local_max_idx() and move(North):
				moved = True
		else:
			if local_y() > 1 and move(South):
				moved = True

		# Fallback if preferred direction was blocked
		if not moved:
			moved = (move(East) or
					 move(West) or
					 move(North) or
					 move(South))
		if moved:
			moves_made += 1
		
def seek_apple_safe(apple_target):
	mx, my = local_x(), local_y()
	
	if get_entity_type() == Entities.Apple:
		new_target = measure()
		moved = move(East) or move(West) or move(North) or move(South)
		return moved, True, new_target

	ax, ay = apple_target
	dx = ax - mx
	dy = ay - my
	moved = False
	
	if abs(dx) >= abs(dy):
		# Try horizontal first
		moved = ((dx > 0 and move(East)) or (dx < 0 and move(West)) or
				 (dy > 0 and (move(North) or move(South))) or
				 (dy <= 0 and (move(South) or move(North))))
	else:
		# Try vertical first
		moved = ((dy > 0 and move(North)) or (dy < 0 and move(South)) or
				 (dx > 0 and (move(East) or move(West))) or
				 (dx <= 0 and (move(West) or move(East))))
	return moved, False, apple_target

def try_move(direction):
	if move(direction):
		return True
	change_hat(Hats.Top_Hat)
	return False
	
def do_hamiltonian_path():
	step = 0
	while True:
		for x in range(local_size()):
			if x % 2 == 0:
				while local_y() < local_max_idx():
					if not try_move(North):
						return 
			else:
				while local_y() > 1:
					if not try_move(South):
						return 
			if x < local_max_idx():
				if not try_move(East):
					return 
		if local_y() > 0:
			if not try_move(South):
				return
		while local_x() > 0:
			if not try_move(West):
				return 
		step += 1

def create_snake():
	change_hat(Hats.Top_Hat)
	while local_x() > 0:
		move(West)
	while local_y() > 0:
		move(South)
	change_hat(Hats.Dinosaur_Hat)

def eat_target_apples():
	apples_eaten = 0
	target = 32
	apple_target = measure()
	
	if move(East) or move(West) or move(North) or move(South):
		apples_eaten = 1
		#print(apples_eaten)
		
	consecutive_failures = 0
	max_failures = 100
		
	while apples_eaten < target:
		moved, ate, new_target = seek_apple_safe(apple_target)
		apple_target = new_target
		if ate:
			apples_eaten += 1
			#print(apples_eaten)
			if apples_eaten > 16:
				do_spacing_pass(apples_eaten)
			consecutive_failures = 0
		elif moved:
			consecutive_failures = 0
		else:
			consecutive_failures += 1
		if consecutive_failures >= max_failures:
			#print("Dino got trapped while seeking apples! Canceling early.")
			change_hat(Hats.Top_Hat)
			return False
			
	print("Switching to Hamiltonian path")
	return True	

def farm_bones():
	create_snake()
	if eat_target_apples():
		do_hamiltonian_path()
		
while True:
	farm_bones()
				
