import cv2


def detect_ambulance(results, model, frame):
    
    ambulance_detected = False

    for result in results:
        boxes = result.boxes

        for box in boxes:
            cls = int(box.cls[0])
            label = model.names[cls]

            if label.lower() == "ambulance":
                ambulance_detected = True

                x1, y1, x2, y2 = map(int, box.xyxy[0])
                frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

    return ambulance_detected, frame