# Depression Detection System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![TensorFlow 2.x](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)](https://www.tensorflow.org/)

An AI-driven system designed to detect depression from facial images using Deep Learning. This project features a Convolutional Neural Network (CNN) model trained on a curated dataset, integrated with a Flask API for real-time predictions and helpful wellness suggestions.

---

## 📖 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Model Deployment](#-model-deployment)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

- **Automated Detection:** Uses a trained CNN model to classify facial images as indicating depression or not.
- **Actionable Suggestions:** Provides randomized wellness suggestions based on the detection results.
- **RESTful API:** Easy-to-use Flask API for integrating the detection system into web or mobile applications.
- **Interactive Notebooks:** Documented Jupyter notebooks detailing the training process and data argumentation.
- **Demo Content:** Ready-to-use video demonstrations of the system in action.

---

## 🛠 Tech Stack

- **Deep Learning Framework:** [TensorFlow](https://www.tensorflow.org/) / [Keras](https://keras.io/)
- **Web Framework:** [Flask](https://flask.palletsprojects.com/)
- **Computer Vision:** [OpenCV](https://opencv.org/)
- **Data Manipulation:** [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Image Processing:** [Pillow (PIL)](https://python-pillow.org/)
- **Machine Learning Utilities:** [Scikit-learn](https://scikit-learn.org/), [Joblib](https://joblib.readthedocs.io/)

---

## 📁 Project Structure

```text
.
├── code.ipynb             # Model training and data preparation notebook
├── code - 2 .ipynb         # Extended notebook with additional processing
├── data/                  # Directory for dataset storage (images & CSV)
├── deploy/                # Deployment-related scripts and model files
│   ├── api.py             # Flask API implementation
│   ├── load_model.py      # Helper script for model loading and inference
│   ├── mdoel.h5           # Pre-trained Keras model weights
│   └── images/            # Directory for uploaded images via API
├── training_2/            # Secondary training artifacts
├── videos/                # Demo videos of the system
└── requirements.txt       # Project dependencies
```

---

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/depression-detection.git
cd depression-detection
```

### 2. Set up a Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 💻 Usage

### Running the API
To start the Flask server for real-time detection:
```bash
cd deploy
python api.py
```
The server will start at `http://0.0.0.0:5000`.

### API Endpoints

#### `POST /uploader`
Upload an image for analysis.

- **Request Body:** Multi-part form-data with a `file` field.
- **Response:** JSON object containing the prediction result and wellness suggestions.

**Sample Request (using cURL):**
```bash
curl -X POST -F "file=@path_to_your_image.png" http://localhost:5000/uploader
```

**Sample Response:**
```json
{
  "obj": "have a depression",
  "suggestions": [
    "you must visit the doctor",
    "Talk to a friend or loved one",
    "Go for a walk in nature",
    ...
  ]
}
```

---

## 🧠 Model Deployment

The model uses a CNN architecture with the following layers:
- **Conv2D & MaxPooling:** For feature extraction.
- **Flatten & Dense:** For classification.
- **Dropout:** To prevent overfitting.

Input shape is expected to be `(48, 48, 3)`. The pre-trained weights are stored in `deploy/mdoel.h5`.

---

## 🤝 Contributing

Contributions are welcome! If you'd like to improve the model or the API, please follow these steps:
1. Fork the project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 🙏 Acknowledgements

- Built for mental health awareness and early detection.
- Special thanks to the contributors and open-source libraries that made this possible.
