# 🧠 Real-Time ASL Translator using CNN

This is my **first major project**, built as part of my journey in learning Artificial Intelligence and Computer Vision.  
It is a **Real-Time American Sign Language (ASL) Translator** that uses a **Convolutional Neural Network (CNN)** to recognize hand gestures through a webcam and translate them into corresponding letters or words.

I have taken help from **various AI tools** (including ChatGPT and others) for **debugging, structuring ideas, and improving the project’s overall design and implementation**.  
This project represents my learning, experimentation, and enthusiasm for AI-driven applications.

---

## 🚀 Features
- Real-time ASL recognition using a trained CNN model.
- Live webcam prediction with OpenCV.
- Image-based testing for pre-captured gestures.
- JSON label mapping for character classification.
- Simple and beginner-friendly Python implementation.

---

## 🧰 Project Structure
ASL_Translator/
│
├── models/                 # Saved models for gesture prediction
├── A_test.jpg              # Sample test images for validation
├── B_test.jpg
├── C_test.jpg
│
├── check_cv.py             # Script to verify camera and OpenCV setup
├── predict_images.py       # Predict ASL gestures from static images
├── realtime_predict.py     # Real-time hand gesture recognition
│
├── labels.json             # Label mapping for gesture classes
├── requirements.txt        # Dependencies for the project
├── .gitignore              # Files and folders to ignore in Git
└── README.md               # Project documentation

---

## 🧩 Requirements
To install all dependencies, simply run:
```bash
pip install -r requirements.txt
Main libraries used:

OpenCV

TensorFlow

NumPy

Keras

Pillow

🧪 How to Use
🖼️ Predict from Images

Run this command to predict gestures from image files:

python predict_images.py

📹 Real-Time Prediction (Webcam)

Run this command for live hand gesture recognition using your webcam:

python realtime_predict.py


Make sure your camera is connected and the trained model file (asl_model.h5) is placed in the correct directory.

🧠 Model Information

The CNN model (asl_model.h5) was trained using a custom dataset of ASL gestures.

Due to GitHub’s file size limitations, the model file is not included here.

You can download it from this link (or train your own model):
➤ [Add your model download link here]

💡 Future Improvements

Extend support to recognize full ASL words and sentences.

Implement a GUI for better user interaction.

Optimize model for better accuracy and lower latency.

❤️ Acknowledgements

I’d like to thank:

Open-source AI communities and tutorials for guidance.

AI tools like ChatGPT for helping me debug, improve, and refine my code.

My peers and mentors who encouraged me to explore machine learning.

📜 License

This project is released under the MIT License — feel free to use and modify it for learning or improvement purposes.

⭐ If you find this project interesting, consider starring the repository on GitHub!


---

✅ **Next Step:**  
After creating your `.gitignore`, `requirements.txt`, and this `README.md`, you can now safely initialize Git and push to GitHub — your repo will look clean, professional, and complete.  

Would you like me to make a short **README version for your GitHub description section** (the small summary under the repo title)?
