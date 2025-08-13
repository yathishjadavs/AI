import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import pyjokes
import os
import requests

def sptext(): 
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("Recognizing....")
            data = recognizer.recognize_google(audio)
            print("You said:", data)
            return data
        except sr.UnknownValueError:
            print("Not understood")
            return ""

def speechtx(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # Female voice
    engine.setProperty('rate', 190)
    engine.say(x)
    engine.runAndWait()

def greet_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speechtx("Good morning!")
    elif hour < 18:
        speechtx("Good afternoon!")
    else:
        speechtx("Good evening!")

if __name__ == '__main__':
    greet_user()
    text = sptext()
    data1 = text.lower()

    if "your name" in data1:
        speechtx("My name is Peter")
    elif "old are you" in data1:
        speechtx("I am two years old")
    elif "time" in data1:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speechtx("The time is " + time)
    elif "insta" in data1:
        webbrowser.open("https://www.instagram.com/yathish_s_jadav_")
    elif "youtube" in data1:
        webbrowser.open("https://www.youtube.com/")
    elif "linkedin" in data1:
        webbrowser.open("https://www.linkedin.com/in/yathishjadav")
    elif "joke" in data1:
        joke = pyjokes.get_joke()
        speechtx(joke)
    elif "search" in data1:
        speechtx("What should I search for?")
        query = sptext()
        webbrowser.open(f"https://www.google.com/search?q={query}")
    elif "note" in data1:
        speechtx("What should I write down?")
        note = sptext()
        with open("note.txt", "w") as f:
            f.write(note)
        speechtx("Note saved")
    elif "weather" in data1:
        city = "Bengaluru"  # You can replace with your city
        api_key = "YOUR_OPENWEATHER_API_KEY"  # get from openweathermap.org
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            r = requests.get(url).json()
            temp = r['main']['temp']
            desc = r['weather'][0]['description']
            speechtx(f"The weather in {city} is {desc} with a temperature of {temp} degrees Celsius")
        except:
            speechtx("Sorry, I could not get the weather")
    elif "open notepad" in data1:
        os.system("notepad.exe")
    elif "open calculator" in data1:
        os.system("calc.exe")
    else:
        speechtx("I did not understand that")
