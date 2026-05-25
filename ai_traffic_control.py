import traci

# Start SUMO
sumo_cmd = ["sumo-gui", "-c", "test.sumocfg"]
traci.start(sumo_cmd)

traffic_light_id = traci.trafficlight.getIDList()[0]

print("🚦 SUMO connected")

def make_signal_green():
    print("🚦 TURNING SIGNAL GREEN IN SUMO")

    # Set traffic light phase (0 = green, depends on your config)
    traci.trafficlight.setPhase(traffic_light_id, 0)

# Keep simulation running
while True:
    traci.simulationStep()