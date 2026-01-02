import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.optimizers import Adam
import joblib
import cv2
import numpy as np
import random


def load_model(input_shape=(48, 48, 3), num_classes=2):
    model = Sequential()

    model.add(Conv2D(32, (3, 3), activation='relu', input_shape=input_shape))
    model.add(MaxPooling2D(pool_size=(2, 2)))

    model.add(Conv2D(64, (3, 3), activation='relu'))
    model.add(MaxPooling2D(pool_size=(2, 2)))

    model.add(Conv2D(128, (3, 3), activation='relu'))
    model.add(MaxPooling2D(pool_size=(2, 2)))

    model.add(Flatten())

    model.add(Dense(128, activation='relu'))
    model.add(Dropout(0.5))  

    model.add(Dense(num_classes, activation='softmax'))  
    model.compile(optimizer=Adam(), loss='categorical_crossentropy', metrics=['accuracy'])
    
    model.load_weights('deploy\mdoel.h5')
    

    return model


model=load_model()

d={
    0:"don't have a depression",
    1:"have a depression"
}

suggestions = {
    1: [
        "Talk to a friend or loved one",
        "Go for a walk in nature",
        "Practice deep breathing exercises",
        "Listen to uplifting music",
        "Write down your feelings in a journal",
        "Try a new hobby or creative activity",
        "Watch a comforting or funny movie",
        "Do some light exercise like yoga",
        "Take a break from social media",
        "Practice mindfulness or meditation",
        "Make yourself a healthy meal",
        "Read a good book",
        "Take a warm bath or shower",
        "Focus on a small task or goal",
        "Spend time with a pet",
        "Get enough sleep",
        "Volunteer or help someone in need",
        "Declutter or organize your space",
        "Try guided relaxation or visualizations",
        "Seek professional help if needed"
    ],
    0: [
        "Practice gratitude daily",
        "Stay socially connected",
        "Set personal growth goals",
        "Keep a consistent sleep schedule",
        "Stay physically active",
        "Limit screen time",
        "Plan fun or relaxing activities",
        "Eat balanced, nourishing meals",
        "Practice mindfulness regularly",
        "Give yourself downtime",
        "Reflect on your values and align your actions",
        "Celebrate small wins and progress",
        "Spend time in nature",
        "Do things that make you laugh",
        "Journal your thoughts",
        "Avoid burnout by saying 'no' when needed",
        "Listen to motivational podcasts",
        "Check in on friends or family",
        "Learn something new regularly",
        "Balance your work-life and make space for play"
    ]
}


def get_random_suggestions(category,num=5):
    return random.sample(suggestions[category], num)


def pip_line(image_path):
    image=cv2.imread(str(image_path))
    imageee=cv2.resize(image,(48,48))
    imageee=imageee/255.0
    res= model.predict(np.array([imageee]))
    return np.argmax(res)

# model.save_weights('deploy\mdoel.h5')