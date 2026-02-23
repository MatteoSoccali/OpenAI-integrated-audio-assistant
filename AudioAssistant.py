#A voice-controlled assistant that integrates OpenAI API for natural language
#processing and speech recognition. The project features real-time audio input processing, 
# intelligent conversation management, and seamless API integration for advanced AI-powered interactions.


import openai
import speech_recognition as sr
import pyttsx3
import re
from gtts import gTTS
import pygame
import time
import os

# API key
client = openai.OpenAI(api_key="***") #API key removed for privacy reasons 
#text-to-speech
tts = pyttsx3.init()
tts.setProperty('rate', 200) 

#voice
voci = tts.getProperty('voices')
for i, voce in enumerate(voci):
    print(f"{i}: {voce.name}")
tts.setProperty('voice', voci[0].id)  


def pulisci_testo(testo):
    testo = re.sub(r'\*+', '', testo) 
    testo = re.sub(r'[_~>`]', '', testo) 
    testo = re.sub(r':[a-zA-Z0-9_]+:', '', testo)  
    return testo.strip()

#Riconoscimento vocale
def ascolta():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("In ascolto...")
        audio = r.listen(source, timeout=10, phrase_time_limit=5)  # Timeout più lungo
    try:
        text = r.recognize_google(audio, language="it-IT")
        print("Hai detto:", text)
        return text
    except:
        print("Errore di trascrizione.")
        return None

#Richiesta a GPT
def chiedi_a_gpt(prompt):
    print(" Chiedo a GPT...")
    risposta = client.chat.completions.create(
        model="gpt-4",  
        messages=[{"role": "user", "content": prompt}], 
        max_tokens=150  
    return risposta.choices[0].message.content

#Funzione per la risposta vocale
def parla(testo):
    testo_pulito = pulisci_testo(testo)
    print("Assistente (gTTS):", testo_pulito)

    # Salva audio
    tts = gTTS(text=testo_pulito, lang='it')
    nome_file = "risposta.mp3"
    tts.save(nome_file)

    #buffer 
    pygame.mixer.init(buffer=512)  

    #delay
    pygame.mixer.music.load(nome_file)

    time.sleep(0.5)

    #start
    pygame.mixer.music.play()

    #end
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.quit()
    if os.path.exists(nome_file):
        os.remove(nome_file)

#Loop 
attivo = False
domanda_in_completamento = False

while True:
    frase = ascolta()
    if frase:
        if not attivo and "Ciao" in frase:
            print(" Attivato! Dimmi pure...")
            parla("Ciao, sono Matteo, il tuo assistente personale, come posso aiutarti?")
            attivo = True
        elif attivo and not domanda_in_completamento:
            print("Attendo che tu finisca la domanda...")
            domanda_in_completamento = True  

            #Delay before GPT
            time.sleep(1) 

            # GPT answer
            risposta = chiedi_a_gpt(frase)  
            print(" GPT:", risposta)
            parla(risposta)  

            domanda_in_completamento = False  #flag reset
            attivo = False  #standby


#made by Matteo Soccali
#Milano, 2025
