# 🤖 AI-Based Indian Sign Language System  

This project is a web-based application that converts spoken English into **Indian Sign Language (ISL)** and visualizes it using an animated 3D avatar. It combines speech recognition, natural language processing, and real-time 3D rendering to create an accessible and interactive communication tool.

The system captures voice or text input, processes it into ISL-friendly structure, and generates corresponding avatar animations. It also includes user authentication and history tracking for a personalized experience.

---

## 🚀 Features  

- **Speech Recognition**  
  Capture spoken English directly in the browser using the Web Speech API.

- **Text Preprocessing**  
  Cleans and simplifies input by expanding contractions, handling time formats, and removing unnecessary words.

- **ISL Structure Conversion**  
  Extracts key words and tense markers using NLP (spaCy) to form grammatically relevant ISL sequences.

- **3D Avatar Animation**  
  Displays ISL gestures through a dynamically animated 3D avatar.

- **Dynamic Animation Loading**  
  Loads sign modules (letters/words) on demand, making the system scalable and easy to extend.

- **User Authentication**  
  Secure sign-up and login with session-based authentication.

- **User Dashboard**  
  - **New Input:** Convert speech/text into ISL animation  
  - **History:** View and manage previous translations  

- **Translation History**  
  Stores user-specific translations for later review and management.

- **Responsive UI**  
  Works seamlessly across devices and screen sizes.

- **Theme Support**  
  Toggle between light and dark modes.

---

## 🛠️ Tech Stack  

### Frontend  
- HTML, CSS, JavaScript  
- Three.js (3D rendering)  
- GLTFLoader (3D model loading)  
- Fetch API  
- Feather Icons  

### Backend  
- Python  
- Flask  
- Flask-CORS  
- NLTK  
- spaCy  
- PyMongo  
- python-dotenv  

### Database  
- MongoDB Atlas  

---

## ⚙️ Setup & Installation  

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd <project-folder>
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/macOS
   venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install spaCy model**
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Configure environment variables**
   Create a `.env` file in the root directory:
   ```
   MONGO_URI=your_mongodb_uri
   SECRET_KEY=your_secret_key   # optional (recommended for production)
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Access the app**
   Open your browser and go to:
   ```
   http://127.0.0.1:5000/
   ```

---

## 📖 Usage  

1. **Register / Login**  
   Create a new account or log in using your credentials.

2. **Dashboard Options**  
   - **New Input:** Convert speech or text into ISL animation  
   - **Existing History:** View past translations  

3. **Translate**  
   - Choose **Voice** or **Text** input  
   - Speak or type your sentence  
   - View the generated ISL animation  

4. **Manage History**  
   Access saved translations, delete entries, or clear history.

5. **Logout**  
   Securely end your session from the navigation menu.

---

## 🤝 Contributing  

Contributions are welcome!  
Feel free to open issues, suggest features, or submit pull requests to improve the project.