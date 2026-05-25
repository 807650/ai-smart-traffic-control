import traci
import sumolib

SUMO_BINARY = "sumo-gui"
SUMO_CONFIG = "sumo/config.sumocfg"

traci.start([SUMO_BINARY, "-c", SUMO_CONFIG])

print("Traffic Lights:", traci.trafficlight.getIDList())

traci.close()