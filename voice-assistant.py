import requests
import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I couldn't understand.")
        return ""

def get_custom_response(command):
    url = "http://127.0.0.1:5000/get-response"
    data = {"command": command}
    response = requests.post(url, json=data)
    return response.json().get("response", "No response found.")

while True:
    command = listen()
    if "exit" in command:
        speak("Exiting. Goodbye!")
        break
    if command:
        reply = get_custom_response(command)
        print("Assistant:", reply)
        speak(reply)
