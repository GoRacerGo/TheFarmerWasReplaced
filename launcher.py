#launcher.py
import config

def launch(main):
	size = get_world_size()
	
	if config.use_quadrants:
		half = size // 2
		for x_start, y_start in (
			(0, 0),
			(half, 0),
			(0, half),
			(half, half),
		):
			config.x_offset = x_start
			config.y_offset = y_start
			config.section_size = half
			spawn_drone(main)
	else:
		config.x_offset = 0
		config.y_offset = 0
		config.section_size = size
		main()