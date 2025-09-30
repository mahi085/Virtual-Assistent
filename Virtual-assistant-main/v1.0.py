import pyttsx3
import speech_recognition as sr
import wikipedia
import datetime
import webbrowser
import pywhatkit
import os
try:
    from AppOpener import run as app_run
except ImportError:
    app_run = None
try:
    import keyboard
except ImportError:
    keyboard = None
try:
    from googletrans import Translator
except ImportError:
    Translator = None

# Initialize voice engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id if len(voices) > 1 else voices[0].id)
engine.setProperty('rate', 160)

def speak(audio):
    """Text to speech function"""
    engine.say(audio)
    engine.runAndWait()

def intro():
    """Introduction message"""
    speak("Allow me to introduce myself, I am ADVIKA, a virtual Assistant, here to help you with various tasks.")

def takeCommand():
    """Listen and recognize English speech"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.energy_threshold = 300
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("Listening timeout...")
            return "None"
    
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}\n")
        return query
    except sr.UnknownValueError:
        print("Could not understand audio...")
        return "None"
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return "None"
    except Exception as e:
        print(f"Error: {e}")
        return "None"

def takeCommand_hindi():
    """Listen and recognize Hindi speech"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening in Hindi...")
        r.pause_threshold = 1
        r.energy_threshold = 300
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("Listening timeout...")
            return "None"
    
    try:
        print("Recognizing Hindi...")
        query = r.recognize_google(audio, language='hi-IN')
        print(f"You said (Hindi): {query}\n")
        return query
    except sr.UnknownValueError:
        print("Could not understand audio...")
        return "None"
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return "None"
    except Exception as e:
        print(f"Error: {e}")
        return "None"

def telltime():
    """Tell current time with greeting"""
    now = datetime.datetime.now()
    if now.hour < 12:
        greeting = "Good morning"
    elif now.hour < 16:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"
    
    return f"{greeting}, it's {now.hour}:{now.minute:02d}"

def tran():
    """Translate Hindi to English"""
    if Translator is None:
        speak("Translation module not available")
        return
    
    speak("Tell me the line, sir!")
    line = takeCommand_hindi()
    if line != "None":
        try:
            translator = Translator()
            result = translator.translate(line, dest="en")
            speak(f"Translation: {result.text}")
        except Exception as e:
            speak("Sorry, translation failed")
            print(f"Translation error: {e}")

def YTauto():
    """YouTube automation controls"""
    if keyboard is None:
        speak("Keyboard control module not available")
        return
    
    speak("What's your command?")
    query = takeCommand().lower()
    
    if query == "None":
        return
    
    if 'pause' in query or 'play' in query:
        keyboard.press_and_release('space')
    elif 'restart' in query:
        keyboard.press_and_release('0')
    elif 'mute' in query or 'unmute' in query:
        keyboard.press_and_release('m')
    elif 'skip' in query:
        keyboard.press_and_release('l')
    elif 'back' in query:
        keyboard.press_and_release('j')
    elif 'full screen' in query:
        keyboard.press_and_release('f')
    elif 'film mode' in query:
        keyboard.press_and_release('t')
    else:
        speak("Command not recognized")

def CloseApp(query):
    """Close applications"""
    speak("Ok sir, closing application.")
    
    if 'youtube' in query or 'edge' in query:
        os.system("TASKKILL /F /im msedge.exe")
    elif 'chrome' in query:
        os.system("TASKKILL /F /im chrome.exe")
    elif 'whatsapp' in query:
        os.system("TASKKILL /F /im whatsapp.exe")
    elif 'file explorer' in query:
        os.system("TASKKILL /F /im explorer.exe")
    elif 'vs code' in query or 'code' in query:
        os.system("TASKKILL /F /im code.exe")
    else:
        speak("Application not recognized")

def OpenSong():
    """Play songs"""
    speak("What do you want to play?")
    songname = takeCommand().lower()
    
    if songname == "None":
        return
    
    # Check for local song first
    if 'kesariya' in songname:
        song_path = 'C:\\Users\\UP43R\\Downloads\\Music\\kesariya.mp3'
        if os.path.exists(song_path):
            os.startfile(song_path)
        else:
            speak("Local file not found, playing on YouTube")
            pywhatkit.playonyt(songname)
    else:
        pywhatkit.playonyt(songname)

def OpenWeb():
    """Open websites"""
    speak("Which website, sir?")
    web = takeCommand().lower()
    
    if web == "None":
        return
    
    web = web.replace("website", "").replace("advika", "").strip()
    search = f"https://www.{web}.com"
    speak("Opening it, sir")
    webbrowser.open(search)

def Whatsapp():
    """Send WhatsApp message"""
    speak("Tell me the message!")
    msg = takeCommand()
    
    if msg == "None":
        speak("Message not received")
        return
    
    try:
        hour = int(datetime.datetime.now().hour)
        minute = int(datetime.datetime.now().minute) + 2  # Changed to 2 minutes for safety
        pywhatkit.sendwhatmsg("+917275882800", msg, hour, minute, 25)
        speak("Message will be sent, sir.")
    except Exception as e:
        speak("Sorry, could not send message")
        print(f"WhatsApp error: {e}")

def features():
    """Main feature loop"""
    # Startup greeting
    speak(telltime() + ", I am ADVIKA, system is ready.")
    
    while True:
        query = takeCommand().lower()
        
        if query == "None":
            continue
        
        # Basic commands
        if 'tell time' in query or 'what time' in query:
            speak(telltime())
        
        elif 'take a break' in query or 'exit' in query or 'quit' in query:
            speak("Ok sir, call me when you need. Goodbye!")
            break
        
        # Open applications
        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")
        
        elif 'open chrome' in query:
            speak("Opening Chrome")
            if app_run:
                app_run("Google Chrome")
            else:
                speak("App opener not available")
        
        elif 'open whatsapp' in query:
            speak("Opening WhatsApp")
            if app_run:
                app_run("WhatsApp")
            else:
                speak("App opener not available")
        
        elif 'open file explorer' in query:
            speak("Opening File Explorer")
            os.startfile("explorer.exe")
        
        elif 'open vs code' in query:
            speak("Opening VS Code")
            if app_run:
                app_run("Visual Studio Code")
            else:
                speak("App opener not available")
        
        # Wikipedia search
        elif 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query_text = query.replace("wikipedia", "").strip()
            try:
                results = wikipedia.summary(query_text, sentences=2)
                speak("According to Wikipedia")
                speak(results)
            except Exception as e:
                speak("Sorry, could not find information")
                print(f"Wikipedia error: {e}")
        
        # Interaction commands
        elif 'say hello to' in query:
            name = query.replace("say hello to", "").strip()
            speak("Hello " + name)
        
        elif 'repeat' in query:
            phrase = query.replace("repeat", "").strip()
            speak(phrase)
        
        elif 'your name' in query:
            speak("My name is ADVIKA")
        
        elif 'who are you' in query:
            intro()
        
        # Search commands
        elif 'youtube search' in query:
            search_query = query.replace("youtube search", "").strip()
            search_url = f"https://www.youtube.com/results?search_query={search_query}"
            webbrowser.open(search_url)
        
        elif 'google search' in query:
            search_query = query.replace("google search", "").strip()
            pywhatkit.search(search_query)
        
        # Play music
        elif 'play song' in query or 'play music' in query:
            OpenSong()
        
        # Translator
        elif 'translator' in query or 'translate' in query:
            tran()
        
        # YouTube controls
        elif 'control youtube' in query or 'youtube control' in query:
            YTauto()
        
        # Reminders
        elif 'remember that' in query:
            msg = query.replace("remember that", "").replace("advika", "").strip()
            try:
                with open("dataremind.txt", "w") as rem:
                    rem.write(msg)
                speak("Ok sir, I will remember that.")
            except Exception as e:
                speak("Could not save reminder")
                print(f"Reminder error: {e}")
        
        elif 'what do you remember' in query:
            try:
                with open("dataremind.txt", "r") as rem:
                    content = rem.read()
                    if content:
                        speak("You told me that " + content)
                    else:
                        speak("I don't have any reminders saved")
            except FileNotFoundError:
                speak("I don't have any reminders saved")
            except Exception as e:
                speak("Could not read reminder")
                print(f"Reminder error: {e}")
        
        # Close applications
        elif 'close' in query:
            CloseApp(query)
        
        # WhatsApp message
        elif 'whatsapp message' in query or 'send message' in query:
            Whatsapp()
        
        # Open website
        elif 'open website' in query:
            OpenWeb()
        
        elif 'launch' in query:
            site = query.replace("launch", "").replace("advika", "").strip()
            search_url = f"https://www.{site}.com"
            webbrowser.open(search_url)
            speak("Opening it, sir")
        
        else:
            speak("Command not recognized. Please try again.")

if __name__ == "__main__":
    try:
        features()
    except KeyboardInterrupt:
        speak("Shutting down ADVIKA. Goodbye!")
    except Exception as e:
        print(f"Critical error: {e}")
        speak("An error occurred. Shutting down.")