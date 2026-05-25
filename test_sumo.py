import traci

sumoBinary = r"C:\Program Files (x86)\Eclipse\Sumo\bin\sumo-gui.exe"
sumoConfig = "test.sumocfg"

print("Opening SUMO...")

traci.start([sumoBinary, "-c", sumoConfig])

input("Press Enter to close...")

traci.close()