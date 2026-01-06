import speech_recognition as sr

def listen_and_recognize():
    
    recognizer = sr.Recognizer()

   
    with sr.Microphone() as source:
        print("Adjusting for ambient noise... Please wait.")
        recognizer.adjust_for_ambient_noise(source, duration=5)
        print("Listening...")
        
        # Capture the audio
        audio = recognizer.listen(source)

        try:
            
            print("Recognizing...")
            text = recognizer.recognize_google(audio)
            print("You said: " + text)
        except sr.UnknownValueError:
            print("Sorry, could not understand the audio.")
        except sr.RequestError as e:
            print("Sorry, there was an error with the speech recognition service; {0}".format(e))

if __name__ == "__main__":
    listen_and_recognize()
