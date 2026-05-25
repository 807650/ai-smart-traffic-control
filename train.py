from ultralytics import YOLO

# Load base model
model = YOLO("yolov8n.pt")

# Train model
model.train(
    data="data.yaml",
    epochs=40,
    imgsz=640
)