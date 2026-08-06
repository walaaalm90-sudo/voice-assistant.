from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import speech_recognition as sr
from gtts import gTTS
import os
import playsound
import datetime
from dotenv import load_dotenv

load_dotenv() #    .env 

app = Flask(__name__)
CORS(app)

def speak(text):
    tts = gTTS(text=text, lang='ar')
    tts.save("response.mp3")
    playsound.playsound("response.mp3")
    os.remove("response.mp3")

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1)
        print("اسمعك...")
        audio = r.listen(source, timeout=8, phrase_time_limit=8)
    try:
        text = r.recognize_google(audio, language='ar-SA')
        print("انت قلت:", text)
        return text
    except:
        return None

def get_response(user_text):
    user_text = user_text.lower()
    if "السلام" in user_text or "مرحبا" in user_text:
        return "وعليكم السلام ورحمة الله، كيف اقدر اساعدك؟"
    elif "الساعة" in user_text or "الوقت" in user_text:
        now = datetime.datetime.now().strftime('%H:%M')
        return f"الساعة الان {now}"
    elif "اسمك" in user_text:
        return "انا المساعد الصوتي العربي حقك"
    elif "كيفك" in user_text:
        return "انا بخير الحمدلله، انت كيفك؟"
    else:
        return "فهمت عليك. تحب نتكلم عن ايش؟"

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/talk', methods=['POST'])
def talk():
    user_text = listen()
    if user_text:
        response = get_response(user_text)
    else:
        response = "ما سمعتك كويس، ممكن تعيد؟"
    
    speak(response)
    return jsonify({"user": user_text, "bot": response})

if __name__ == '__main__':
    app.run(debug=True)