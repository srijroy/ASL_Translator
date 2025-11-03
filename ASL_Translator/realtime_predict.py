import cv2
import numpy as np
import tensorflow as tf
import mediapipe as mp
import json

# Load model and labels
model = tf.keras.models.load_model("asl_model.h5")
with open("labels.json", "r") as f:
    class_names = json.load(f)

IMG_SIZE = 64
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Get bounding box from landmarks
            x_coords = [lm.x for lm in hand_landmarks.landmark]
            y_coords = [lm.y for lm in hand_landmarks.landmark]
            xmin = int(min(x_coords) * w) - 20
            xmax = int(max(x_coords) * w) + 20
            ymin = int(min(y_coords) * h) - 20
            ymax = int(max(y_coords) * h) + 20

            xmin = max(0, xmin)
            ymin = max(0, ymin)
            xmax = min(w, xmax)
            ymax = min(h, ymax)

            hand_img = frame[ymin:ymax, xmin:xmax]
            if hand_img.size == 0:
                continue

            # Blur background
            frame = cv2.GaussianBlur(frame, (15, 15), 0)
            frame[ymin:ymax, xmin:xmax] = hand_img  # overlay unblurred hand

            # Preprocess for model
            img = cv2.resize(hand_img, (IMG_SIZE, IMG_SIZE))
            img = img / 255.0
            img = np.expand_dims(img, axis=0)

            # Predict
            prediction = model.predict(img, verbose=0)
            class_index = np.argmax(prediction)
            confidence = np.max(prediction)
            predicted_class = class_names[str(class_index)]

            # Draw results
            cv2.putText(frame, f"{predicted_class} ({confidence*100:.1f}%)",
                        (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)

            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("ASL Translator (with blur)", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
