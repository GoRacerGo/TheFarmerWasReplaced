# early_game.py
# Early game strategy modelled on fastest reset world record.
# Covers bootstrap (1x1) through Pumpkins 2 unlock.
#
# Layout key:  1=grass  2=bush  3=carrot  4=tree  5=pumpkin
# Layouts are written top-to-bottom (first row = highest y in-game).
#
# Core abstraction:
#   run_phase(layout, grass_count, buy_list, exit_conditions)
#     - Each cycle: harvest grass_count grass tiles, sweep the full layout,
#       attempt every unlock in buy_list
#     - Exits when every (unlock, min_tier) pair in exit_conditions is satisfied
#
#   run_1x3(grass_harvests, buy_list, exit_conditions)
#     - 4-step repeating pattern on the 1x3 world: bush, bush, grass, grass
#     - The 4-step period does not align with the 3-tile world; it wraps freely


# ── Movement ──────────────────────────────────────────────────────────────────

def go(tx, ty):
	while get_pos_x() != tx:
		prev = get_pos_x()
		if get_pos_x() < tx:
			move(East)
		else:
			move(West)
		if get_pos_x() == prev:
			break
	while get_pos_y() != ty:
		prev = get_pos_y()
		if get_pos_y() < ty:
			move(North)
		else:
			move(South)
		if get_pos_y() == prev:
			break


# ── Tile handling ─────────────────────────────────────────────────────────────

_SOIL = (Entities.Carrot, Entities.Pumpkin, Entities.Sunflower, Entities.Cactus)

def _ent(k):
	if k == 1:
		return Entities.Grass
	if k == 2:
		return Entities.Bush
	if k == 3:
		return Entities.Carrot
	if k == 4:
		return Entities.Tree
	if k == 5:
		return Entities.Pumpkin
	return None

def _at(layout, x, y):
	rows = len(layout)
	row = rows - 1 - y
	if row < 0 or row >= rows or x < 0 or x >= len(layout[row]):
		return None
	return _ent(layout[row][x])

def handle(entity):
	if get_entity_type() == entity:
		if not can_harvest():
			return
		harvest()
	else:
		harvest()
	if entity == None:
		return
	cost = get_cost(entity)
	for item in cost:
		if num_items(item) < cost[item]:
			return
	if entity in _SOIL:
		if get_ground_type() != Grounds.Soil:
			till()
	elif get_ground_type() == Grounds.Soil:
		till()
	plant(entity)
	if num_items(Items.Water) > 0:
		use_item(Items.Water)
	if num_items(Items.Fertilizer) > 0:
		use_item(Items.Fertilizer)


# ── Unlock helpers ────────────────────────────────────────────────────────────

def _try_buy(u):
	cost = get_cost(u)
	for item in cost:
		if num_items(item) < cost[item]:
			return False
	prev = num_unlocked(u)
	unlock(u)
	if num_unlocked(u) > prev:
		print("Unlocked:", u)
		return True
	return False

def _drones_live():
	return num_unlocked(Unlocks.Megafarm) > 0

def _all_met(conditions):
	for u, min_tier in conditions:
		if num_unlocked(u) < min_tier:
			return False
	return True


# ── Sweep helpers ─────────────────────────────────────────────────────────────

def _sweep(layout, only_rows=None):
	rows = len(layout)
	cols = len(layout[0])
	for y in range(rows):
		if only_rows != None and y not in only_rows:
			continue
		if y % 2 == 0:
			xs = range(cols)
		else:
			xs = range(cols - 1, -1, -1)
		for x in xs:
			go(x, y)
			if layout[rows - 1 - y][x] == 1:
				if get_entity_type() != Entities.Grass:
					if get_ground_type() == Grounds.Soil:
						till()
					plant(Entities.Grass)
			else:
				handle(_at(layout, x, y))


def _harvest_tile(count):
	done = 0
	while done < count:
		if can_harvest():
			harvest()
			done += 1

def _harvest_grass(layout, count):
	rows = len(layout)
	cols = len(layout[0])
	grass_tiles = []
	for y in range(rows):
		for x in range(cols):
			if layout[rows - 1 - y][x] == 1:
				grass_tiles.append((x, y))
	done = 0
	while done < count:
		for x, y in grass_tiles:
			go(x, y)
			if can_harvest():
				harvest()
				done += 1
				if done >= count:
					return


# ── Core phase runners ────────────────────────────────────────────────────────

def _drain_grass(layout):
	rows = len(layout)
	cols = len(layout[0])
	for y in range(rows):
		for x in range(cols):
			if layout[rows - 1 - y][x] == 1:
				go(x, y)
				if can_harvest():
					harvest()

def run_phase(layout, grass_count, buy_list, exit_conditions, only_rows=None, drain_grass=False):
	_sweep(layout, only_rows)
	while not _all_met(exit_conditions):
		if grass_count > 0:
			_harvest_grass(layout, grass_count)
		_sweep(layout, only_rows)
		for u in buy_list:
			_try_buy(u)
	if drain_grass:
		_drain_grass(layout)
	for u in buy_list:
		_try_buy(u)


def run_1x3(harvests_per_visit, buy_list, exit_conditions):
	# 4-step cycle, moving North after each step (wraps freely on the 3-tile world):
	#   step 0: harvest bush if ready, plant bush if not already there
	#   step 1: same
	#   step 2: plant grass if not present, busy-wait for harvests_per_visit grass harvests
	#   step 3: harvest whatever is here, plant grass
	step = 0
	while not _all_met(exit_conditions):
		if step == 0 or step == 1:
			if can_harvest():
				harvest()
			if get_entity_type() != Entities.Bush:
				plant(Entities.Bush)
		elif step == 2:
			if get_entity_type() != Entities.Grass:
				if get_ground_type() == Grounds.Soil:
					till()
				plant(Entities.Grass)
			_harvest_tile(harvests_per_visit)
		else:
			harvest()
			plant(Entities.Grass)
		move(North)
		step = (step + 1) % 4
		for u in buy_list:
			_try_buy(u)


# ── Sunflower pass ────────────────────────────────────────────────────────────

def sunflower_pass(replant_entity):
	sz = get_world_size()
	for y in range(sz):
		for x in range(sz):
			go(x, y)
			handle(Entities.Sunflower)
	ready = False
	while not ready:
		for y in range(sz):
			for x in range(sz):
				go(x, y)
				if get_entity_type() == Entities.Sunflower:
					if num_items(Items.Water) > 0:
						use_item(Items.Water)
					if num_items(Items.Fertilizer) > 0:
						use_item(Items.Fertilizer)
					if measure() >= 7:
						ready = True
	for y in range(sz):
		for x in range(sz):
			go(x, y)
			if get_entity_type() == Entities.Sunflower:
				if measure() >= 7:
					harvest()
					if replant_entity != None:
						handle(replant_entity)


# ── Pumpkin farming ───────────────────────────────────────────────────────────
# measure() on a pumpkin tile returns a unique id shared across the entire
# connected body. When the bottom-left and bottom-right corners share the same
# non-zero id, the field is a single fully-grown pumpkin — harvest it.

def _pumpkin_ready():
	sz = get_world_size()
	go(0, 0)
	first = measure()
	if first == None or first == 0:
		return False
	go(sz - 1, 0)
	last = measure()
	return first == last

def _plant_pumpkins():
	sz = get_world_size()
	for y in range(sz):
		for x in range(sz):
			go(x, y)
			handle(Entities.Pumpkin)

def _replace_dead_pumpkins():
	sz = get_world_size()
	for x in range(sz):
		for y in range(sz):
			go(x, y)
			if get_entity_type() == Entities.Dead_Pumpkin:
				handle(Entities.Pumpkin)

def farm_pumpkins_until(target):
	_plant_pumpkins()
	while num_items(Items.Pumpkin) < target:
		if _pumpkin_ready():
			harvest()
			_plant_pumpkins()
		else:
			_replace_dead_pumpkins()


# ── Layouts ───────────────────────────────────────────────────────────────────
# All layouts written top-to-bottom: first row = highest y (north edge).

# 3x3 stepping-stone layouts
L_3X3_BUSH = [       # top row grass (ignored), bottom two rows all bush — farm wood for Speed 2
	[1, 1, 1],
	[2, 2, 2],
	[2, 2, 2],
]

L_3X3_CARROT = [     # top row grass depot, bottom two rows all bush — farm wood for Carrots 1
	[1, 1, 1],
	[2, 2, 2],
	[2, 2, 2],
]

L_3X3_A = [          # 223/132/132 — mixed, targeting Grass 2
	[2, 2, 3],
	[1, 3, 2],
	[1, 3, 2],
]

L_3X3_B = [          # 232/132/133 — targeting Trees 1
	[2, 3, 2],
	[1, 3, 2],
	[1, 3, 3],
]

L_3X3_C = [          # 434/113/434 — targeting Trees 2 + Expand 3
	[4, 3, 4],
	[1, 1, 3],
	[4, 3, 4],
]

# 4x4
L_4X4 = [            # 3434/4341/3431/4343 — targeting Carrots 2 + Speed 3 + Watering 1 + Expand 4
	[3, 4, 3, 4],
	[4, 3, 4, 1],
	[3, 4, 3, 1],
	[4, 3, 4, 3],
]

# 6x6 layouts
L_6X6_A = [          # 414341/341414/... — targeting Watering 2 + Carrots 3
	[4, 1, 4, 3, 4, 1],
	[3, 4, 1, 4, 1, 4],
	[4, 1, 4, 3, 4, 1],
	[3, 4, 1, 4, 1, 4],
	[4, 1, 4, 3, 4, 1],
	[3, 4, 1, 4, 1, 4],
]

L_6X6_B = [          # 134343/343134/... — targeting Grass 3 → Sunflowers → Fertilizer 1 + Speed 4
	[1, 3, 4, 3, 4, 3],
	[3, 4, 3, 1, 3, 4],
	[1, 3, 4, 3, 4, 3],
	[3, 4, 3, 1, 3, 4],
	[1, 3, 4, 3, 4, 3],
	[3, 4, 3, 1, 3, 4],
]

L_6X6_C = [          # 434143/143434/... — targeting Watering 3
	[4, 3, 4, 1, 4, 3],
	[1, 4, 3, 4, 3, 4],
	[4, 3, 4, 1, 4, 3],
	[1, 4, 3, 4, 3, 4],
	[4, 3, 4, 1, 4, 3],
	[1, 4, 3, 4, 3, 4],
]

L_6X6_D = [          # 431313/313431/... — targeting Pumpkins 1 + 2
	[4, 3, 1, 3, 1, 3],
	[3, 1, 3, 4, 3, 1],
	[4, 3, 1, 3, 1, 3],
	[3, 1, 3, 4, 3, 1],
	[4, 3, 1, 3, 1, 3],
	[3, 1, 3, 4, 3, 1],
]


# ── Early game sequence ───────────────────────────────────────────────────────

def early_game():
	print("=== Early Game ===")

	# 1x1 bootstrap: farm 80 hay (enough for Expand 1 at 30 + Plant 1 at 50)
	while num_items(Items.Hay) < 80:
		harvest()
	unlock(Unlocks.Expand)
	unlock(Unlocks.Plant)

	# 1x3: 4-step cycle, stay on grass tile until 3 harvests — Speed 1 (hay:20)
	run_1x3(3, [Unlocks.Speed],
		[(Unlocks.Speed, 1)])

	# 1x3: same cycle, 6 harvests per grass visit — Expand 2 (wood:20) → 3x3
	run_1x3(6, [Unlocks.Expand],
		[(Unlocks.Expand, 2)])

	# 3x3: bottom two rows bush, top row grass depot — Speed 2 (wood:20)
	run_phase(L_3X3_BUSH, 0,
		[Unlocks.Speed],
		[(Unlocks.Speed, 2)],
		[0, 1], True)

	# 3x3: top row grass depot, bottom two rows bush — Carrots 1 (wood:50) + Grass 1 (hay:100)
	run_phase(L_3X3_CARROT, 0,
		[Unlocks.Carrots, Unlocks.Grass],
		[(Unlocks.Carrots, 1)],
		[0, 1], True)

	# 3x3 A: 223/132/132 — Grass 2 (hay:300)
	run_phase(L_3X3_A, 10,
		[Unlocks.Grass],
		[(Unlocks.Grass, 2)])

	# 3x3 B: 232/132/133 — Trees 1 (wood:50 + carrot:70)
	run_phase(L_3X3_B, 10,
		[Unlocks.Trees],
		[(Unlocks.Trees, 1)])

	# 3x3 C: 434/113/434 — Trees 2 (hay:300) + Expand 3 (wood:30 + carrot:20) → 4x4
	run_phase(L_3X3_C, 10,
		[Unlocks.Trees, Unlocks.Expand],
		[(Unlocks.Trees, 2), (Unlocks.Expand, 3)])

	# 4x4: 3434/... — Carrots 2 + Speed 3 + Watering 1 + Expand 4 → 6x6
	run_phase(L_4X4, 8,
		[Unlocks.Carrots, Unlocks.Speed, Unlocks.Watering, Unlocks.Expand],
		[(Unlocks.Carrots, 2), (Unlocks.Speed, 3), (Unlocks.Watering, 1), (Unlocks.Expand, 4)])

	# 6x6 A: 414341/... — Watering 2 + Carrots 3
	run_phase(L_6X6_A, 0,
		[Unlocks.Watering, Unlocks.Carrots],
		[(Unlocks.Watering, 2), (Unlocks.Carrots, 3)])

	# 6x6 B: 134343/... — Grass 3 + Sunflowers 1
	run_phase(L_6X6_B, 0,
		[Unlocks.Grass, Unlocks.Sunflowers],
		[(Unlocks.Grass, 3), (Unlocks.Sunflowers, 1)])

	sunflower_pass(None)
	_sweep(L_6X6_B)

	# 6x6 B continued — Fertilizer 1 + Speed 4
	run_phase(L_6X6_B, 0,
		[Unlocks.Fertilizer, Unlocks.Speed],
		[(Unlocks.Fertilizer, 1), (Unlocks.Speed, 4)])

	# 6x6 C: 434143/... — Watering 3
	run_phase(L_6X6_C, 0,
		[Unlocks.Watering],
		[(Unlocks.Watering, 3)])

	# 6x6 D: 431313/... — Pumpkins 1 + 2
	run_phase(L_6X6_D, 0,
		[Unlocks.Pumpkins, Unlocks.Pumpkins],
		[(Unlocks.Pumpkins, 2)])

	# Sunflower pass for power, then farm pumpkins as base for the main unlock chain
	sunflower_pass(Entities.Pumpkin)
	farm_pumpkins_until(10000)

	print("Early game complete")


early_game()