import streamlit as st
import speech_recognition as sr
import webbrowser
import pandas as pd
from sklearn.preprocessing import MinMaxScaler


# Setup
st.set_page_config(page_title="🎙️ Voice & Text Chatbot", layout="centered")
st.title("🗣️ Tamil News, stock market & Knowledge Chatbot")

# Initialize recognizer
recognizer = sr.Recognizer()

def recognize_speech():
    with sr.Microphone() as source:
        st.info("🎙️ Listening... Speak now!")
        audio = recognizer.listen(source, timeout=5)
        try:
            text = recognizer.recognize_google(audio)
            st.success(f"🗣️ You said: {text}")
            return text.lower()
        except sr.UnknownValueError:
            st.error("❌ Could not understand audio.")
        except sr.RequestError:
            st.error("❌ Speech recognition service error.")
        return ""

def process_command(command):
    command = command.lower()


    # Web Launch
    if "google" in command:
        webbrowser.open("https://www.google.com")
        return "🌐 Opened Google"

    elif "recommend stocks" in command or "best stocks" in command:
        top_stocks = df_sorted.head(3)[['Company', 'Score']]
        result = "📈 Top Recommended Stocks:\n\n"

        for _, row in top_stocks.iterrows():
         result += f"✅ {row['Company']} (Score: {row['Score']:.2f})\n"
         return result
        
    elif "amazon" in command:
        webbrowser.open("https://www.amazon.in")
        return "🛒 Opened Amazon"
    elif "gmail" in command:
        webbrowser.open("https://mail.google.com/mail/u/0/#inbox")
        return "📧 Opened Gmail"
    elif "yahoo" in command:
        webbrowser.open("https://mail.yahoo.com")
        return "📬 Opened Yahoo Mail"
    elif "guvi" in command:
        webbrowser.open("https://www.zenclass.in/class")
        return "👨‍💻 Opened Guvi"
    elif "naukri" in command:
        webbrowser.open("https://www.naukri.com/mnjuser/homepage")
        return "💼 Opened Naukri"
    
    elif "imdb" in command:
        st.markdown("[open imdb](https://www.imdb.com/)")
        webbrowser.open("https://www.imdb.com/")

    elif "netflix" in command:
        st.markdown("[open netflix](https://www.netflix.com/in/)")
        webbrowser.open("https://www.netflix.com/in/")

    elif "wikipedia" in command:
        st.markdown("[open wikipedia](https://en.wikipedia.org/wiki/Main_Page)")
        webbrowser.open("https://en.wikipedia.org/wiki/Main_Page")

    elif "mothilal oswal" in command:
        st.markdown("[open mothilal oswal](https://www.motilaloswal.com/)")
        webbrowser.open("https://www.motilaloswal.com/")

    elif "indmoney" in command:
        st.markdown("[open indmoney](https://www.indmoney.com/)")
        webbrowser.open("https://www.indmoney.com/")

    elif "icici bank" in command:
        st.markdown("[open icici bank](https://www.icicibank.com/)")
        webbrowser.open("https://www.icicibank.com/")

    elif "hdfc bank" in command:
        st.markdown("[open hdfc bank](https://www.hdfcbank.com/)")   
        webbrowser.open("https://www.hdfcbank.com/") 




    # YouTube Streams
    elif "puthiya thalaimurai" in command:
        st.video("https://youtube.com/live/RUzgphgBRzI")
        return "📰 Live: Puthiya Thalaimurai News"
    elif "polimer news" in command:
        st.video("https://www.youtube.com/watch?v=fKrslMXtNZQ")
        return "📰 Live: Polimer News"
    elif "tamil tech" in command:
        st.video("https://www.youtube.com/@TamilTechOfficial/videos")
        return "🎥 Tamil Tech Channel"
    elif "black sheep" in command:
        st.video("https://www.youtube.com/@BSValue/videos")
        return "🎬 Black Sheep Channel"

    # Knowledge-based (Placeholder)
    elif any(subject in command for subject in ["tamil", "english", "maths", "physics", "chemistry", "computer science"]):
        return f"📚 You asked about **{command}**. (Soon I will answer from books, websites, or documents.)"
    elif any(thing in command for thing in ["astrology", "birds", "fish", "animals", "home appliances", "share market", "dresses", "fruits", "vegetables"]):
        return f"🔍 You asked about **{command}**. More info will be fetched soon!"

    elif "bye" in command:
        return "👋 Goodbye!"
    else:
        return "🤖 Sorry, I didn't understand that."

# Voice Control
if st.button("🎧 Speak Now"):
    voice_input = recognize_speech()
    if voice_input:
        response = process_command(voice_input)
        st.success(response)

# Text Chatbot
user_text = st.chat_input("💬 My name is Lithu. type something")
if user_text:
    st.chat_message("user").write(user_text)    
    bot_response = process_command(user_text)
    st.chat_message("assistant").write(bot_response)
