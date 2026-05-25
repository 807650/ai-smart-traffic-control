import traci

def change_traffic_light():
    try:
        traffic_lights = traci.trafficlight.getIDList()

        for tl in traffic_lights:
            traci.trafficlight.setPhaseDuration(tl, 30)

        # Use correct view name
        traci.gui.setZoom("View #0", 200)

        print("🚑 Ambulance detected")

    except Exception as e:
        print("SUMO Error:", e)