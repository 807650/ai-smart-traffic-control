import cv2
import traci
from ultralytics import YOLO
from sumo_control import change_traffic_light

# Load model
model = YOLO("runs/detect/train8/weights/best.pt")

# Start SUMO
sumoCmd = ["sumo-gui", "-c", "test.sumocfg"]
traci.start(sumoCmd)

# Video
cap = cv2.VideoCapture("ambulance.mp4")

frame_count = 0
paused = False
ambulance_detected = False

while True:

    # SUMO always runs
    traci.simulationStep()

    if not paused:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.resize(frame, (800,600))

        frame_count += 1

        # Run detection every 2 frames
        if frame_count % 2 == 0:

            results = model(frame, imgsz=640, conf=0.2)

            ambulance_detected = False

            for result in results:
                for box in result.boxes:

                    cls = int(box.cls[0])
                    label = model.names[cls]

                    if label.lower() == "ambulance":
                        ambulance_detected = True

                        x1, y1, x2, y2 = map(int, box.xyxy[0])

                        cv2.rectangle(frame,
                                      (x1,y1),
                                      (x2,y2),
                                      (0,255,0),
                                      2)

                        cv2.putText(frame,
                                    "Ambulance",
                                    (x1,y1-10),
                                    cv2.FONT_HERSHEY_SIMPLEX,
                                    0.8,
                                    (0,255,0),
                                    2)

        # Change signal safely
        if ambulance_detected and frame_count % 20 == 0:
            change_traffic_light()

    cv2.imshow("Ambulance Detection", frame)

    key = cv2.waitKey(1) & 0xFF

    # Quit
    if key == ord('q'):
        break

    # Pause / Play
    elif key == ord('p'):
        paused = not paused

    # Forward
    elif key == ord('f'):
        current = cap.get(cv2.CAP_PROP_POS_FRAMES)
        cap.set(cv2.CAP_PROP_POS_FRAMES, current + 30)

    # Backward
    elif key == ord('b'):
        current = cap.get(cv2.CAP_PROP_POS_FRAMES)
        cap.set(cv2.CAP_PROP_POS_FRAMES, current - 30)

cap.release()
cv2.destroyAllWindows()
traci.close()