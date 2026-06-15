from ultralytics import YOLO

# Load a model
model = YOLO("yolov8n.pt")  # load a pretrained model (recommended for training)

# Train the model
results = model.train(
    data="data.yaml",
    epochs=10,
    imgsz=640,
    project="runs",
    name="fruit_detection"
)

# Evaluate model performance on the validation set
metrics = model.val()

print("Training completed. Results saved in runs/fruit_detection")
