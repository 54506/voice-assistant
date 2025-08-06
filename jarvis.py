     
import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import pyaudio
engine = pyttsx3.init('sapi5')
voices  = engine.getProperty('voices')
# print(voices)
engine.setProperty('voice',voices[0].id)
# print(voices[1].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishme():
    hour  = int(datetime.datetime.now().hour) 
    if hour >= 0 and hour <= 12 :
        speak("good morning ")
    elif hour >= 12 and hour < 18 :
        speak("good afternoon ")
    else :
          speak("good evening")

    speak(" i am jarvis  . please tell me how may i help you")  

def takecommand():# it takes microphone input from the user and returns string output
    r = sr.Recognizer()
    with sr.Microphone()as sourse :
        print("listening....")
        r.pause_threshold = 1
        audio = r.listen(sourse)

    try:
        print("recognizing...")
        query = r.recognize_google(audio , language='en-in')
        print("user said :",query)

    except Exception as e:
        print("say that again please...")
        return "none"  
    return query 
if __name__ == "__main__":
    # speak("subham is a good boy")
    wishme()
    # takecommand()
    while True:                            # logic for execting tasks based on query
       query = takecommand().lower()
       if 'wikipedia' in query:
           speak("searching wikipedia...")
           query = query.replace("wikipedia","")
           results = wikipedia.summary(query)
           speak("according to wikipedia")
           print(results)
           speak(results)

       elif "open youtube" in query :
           webbrowser.open("youtube.com")
       elif "open google" in query :
           webbrowser.open("google.com")
       elif "open facebook" in query :
           webbrowser.open("facebook.com")
       elif "the time" in query :
           strTime  = datetime.datetime.now().strftime("%H:%M:%S")
           speak(f"sir, the time is{strTime}")
           print(strTime)    

       elif "open code" in query :
           codePath = "C:\\Users\\sdash\\AppData\\Roaming\\Microsoft\\Windows\\Start Menu\\Programs\\Visual Studio Code\\Visual Studio Code.lnk"
           os.startfile(codePath)


