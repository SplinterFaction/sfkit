include("headers/building_includes_lus.lua")

Building({
	factory = true,
	sway = {
		arm1 = { axis = "x", turn = 14, time = 1.6 },
		arm2 = { axis = "x", turn = -14, time = 1.6 },
		arm3 = { axis = "x", turn = -12, time = 1.3 },
		arm4 = { axis = "x", turn = 12, time = 1.3 },
	},
})
