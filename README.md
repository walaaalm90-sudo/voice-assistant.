# Arabic Voice Assistant

An interactive Arabic voice assistant that allows users to communicate using their microphone. The assistant listens to spoken Arabic, processes the request, and responds with both text and speech.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-2.3-green)
![Status](https://img.shields.io/badge/Status-Completed-success)

---

## Project Overview

This project aims to make interacting with a computer easier through Arabic voice commands.

Instead of typing, users simply click the microphone button, speak, and receive both spoken and written responses.

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **Flask** | Web server and backend |
| **SpeechRecognition** | Convert speech to text |
| **gTTS** | Convert text to natural Arabic speech |
| **playsound** | Play generated audio |
| **HTML5 & CSS3** | User interface design |
| **JavaScript** | Connect the interface with the backend |

---

## Challenges & Solutions

### 1. Microphone Not Working

**Problem:** The browser blocked microphone access and background noise affected recognition.

**Solution:**
- Enabled microphone permissions in the browser.
- Used:

```python
r.adjust_for_ambient_noise(source, duration=1)
```

to reduce ambient noise.

---

### 2. Poor Voice Quality

**Problem:** `pyttsx3` produced unnatural Arabic speech.

**Solution:** Switched to **gTTS**, which provides much more natural Arabic pronunciation.

---

### 3. PyAudio Installation Error

**Problem:**

```
error: Microsoft Visual C++ 14.0 is required
```

**Solution:**

```bash
pip install pipwin
pipwin install pyaudio
```

---

### 4. Repetitive Responses

**Problem:** The assistant always returned the same reply.

**Solution:** Implemented conditional logic in the `get_response()` function to generate different responses based on user commands.

---

### 5. Basic User Interface

**Problem:** The original interface looked plain.

**Solution:** Redesigned the UI with:
- Purple gradient background
- Glassmorphism effect
- Animated microphone button

---

### 6. API Key Security

**Problem:** Risk of accidentally uploading secret keys.

**Solution:**
- Stored secrets in a `.env` file.
- Added `.env` to `.gitignore`.

---

## Features

- Arabic RTL interface
- Animated microphone button
- Voice recognition
- Voice and text responses
- Responsive design
- Supports multiple Arabic commands

---

## Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the application

```bash
python app.py
```

### 3. Open your browser

```
http://127.0.0.1:5000
```

### 4. Click the microphone and start speaking

---

## Supported Commands

| Command | Response |
|---------|----------|
| السلام عليكم | وعليكم السلام ورحمة الله |
| كم الساعة | Displays the current time |
| ما اسمك | Introduces the assistant |output Voice.zip
| كيف حالك | Responds with a greeting |

---

## Future Improvements

- [ ] Integrate ChatGPT for smarter conversations
- [ ] Add weather information
- [ ] Play music with voice commands
- [ ] Save conversation history
- [ ] Support additional Arabic dialects

---
## Output
Iadded a clip to use the project  `output Voice.zip`
## About

This project was developed from scratch as a personal learning project to practice Arabic speech recognition, speech synthesis, and web development using Python and Flask.

---

If you found this project useful, consider giving it a **Star** on GitHub.
