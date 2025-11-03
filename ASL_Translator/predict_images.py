import tensorflow as tf
import numpy as np
import cv2
import os
import json

# Load model
model = tf.keras.models.load_model("asl_model.h5")

# Load label map
with open("labels.json", "r") as f:
    labels = json.load(f)

# Invert label map (int → label)
labels = {int(k): v for k, v in labels.items()}

IMG_SIZE = 64

# Loop through test images
for file in os.listdir():
    if file.endswith("_test.jpg"):
        img = cv2.imread(file)
        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
        img = img / 255.0
        img = np.expand_dims(img, axis=0)

        pred = model.predict(img)
        pred_label = labels[np.argmax(pred)]

        print(f"{file} → Predicted: {pred_label}")
