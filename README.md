# 🎓 TrackMate — Tech Academy & Bootcamp Mentor Bot

> **AI Productivity and AI API Integration for Developers — Final Project**

TrackMate adalah chatbot berbasis AI yang bertindak sebagai **mentor pribadi dan manajer progres** untuk siswa yang sedang mengikuti bootcamp atau akademi teknologi. Chatbot ini dirancang khusus untuk meningkatkan produktivitas belajar, memantau konsistensi coding harian, serta memberikan bimbingan teknis interaktif.

---

## 🌟 Unique Selling Point (USP) & Features

Alih-alih sekadar menjawab pertanyaan coding umum seperti ChatGPT biasa, TrackMate dilengkapi dengan fitur-fitur edtech management khusus:

1. **🤖 AI Mentor Chat (Powered by Google Gemini 1.5 Flash)**
   - Gaya Bahasa: Suportif, encouraging, casual-professional seperti mentor senior IT.
   - Menjawab pertanyaan coding, debugging, arsitektur software, dan memberikan penjelasan beserta contoh kode yang jernih.

2. **🧠 Conversation Memory & Context Awareness**
   - Mengingat konteks percakapan dan progres siswa menggunakan basis data SQLite.
   - Menyesuaikan respons berdasarkan topik aktif dan level siswa.

3. **📚 Curriculum Tracker & Syllabus Navigation**
   - Dilengkapi modul silabus interaktif (HTML/CSS, JS, Python OOP, FastAPI, Git).
   - Siswa dapat mengganti topik belajar aktif kapan saja.

4. **⚡ Interactive Daily Quiz Engine (+XP Gamification)**
   - Menghasilkan soal kuis pilihan ganda secara dinamis (menggunakan Gemini API) berdasarkan topik aktif.
   - Memberikan umpan balik instan, penjelasan jawaban, serta imbalan XP (Experience Points).

5. **🐙 GitHub Commit Checker (Integrasi GitHub REST API)**
   - Memeriksa aktivitas push commit harian pengguna di GitHub (`GET /repos/{owner}/{repo}/commits` atau `/users/{username}/events`).
   - Memberikan bonus XP dan kata-kata motivasi jika pengguna telah melakukan commit hari ini.

6. **🔥 Gamification System**
   - **XP System**: Poin didapat dari bertanya, kuis, dan commit GitHub.
   - **Streak Counter**: Menghitung hari berturut-turut siswa aktif belajar.

---

## 🛠️ Tech Stack

| Component | Technology | Description |
|---|---|---|
| **AI LLM Engine** | Google Gemini 1.5 Flash | Processing natural language, mentoring, & quiz generator |
| **Backend Framework** | Python FastAPI | Asynchronous REST API server & router endpoints |
| **Database & Memory** | SQLite + SQLAlchemy ORM | Storing user sessions, message history, & XP progress |
| **External API** | GitHub REST API v3 | Live commit activity tracking |
| **Frontend UI** | HTML5, Vanilla CSS3, JavaScript (ES6+) | Dark Glassmorphic design system with Responsive Layout |
| **Markdown Renderer** | Marked.js | Formatting code blocks and markdown from LLM |

---

## 📂 Project Structure

```text
trackmate/
├── backend/
│   ├── main.py                  # FastAPI application entry point
│   ├── requirements.txt         # Python dependencies
│   ├── .env                     # API keys & configuration
│   ├── .env.example             # Template env file
│   ├── trackmate.db             # SQLite database (auto-created)
│   ├── core/
│   │   └── config.py            # Settings loader via pydantic
│   ├── database/
│   │   ├── db.py                # Database engine & session maker
│   │   └── models.py            # SQLAlchemy ORM models (Session, Message, Progress)
│   ├── schemas/
│   │   └── chat.py              # Pydantic data validation models
│   ├── services/
│   │   ├── gemini_service.py    # Google Gemini LLM prompt & chat handler
│   │   ├── memory_service.py    # SQLite memory & session manager
│   │   ├── curriculum_service.py# Syllabus topics & quiz generator
│   │   └── github_service.py   # GitHub REST API checker
│   └── routers/
│       ├── chat.py              # POST /api/chat
│       ├── curriculum.py        # GET/POST /api/curriculum
│       └── github.py            # GET /api/github/check
├── frontend/
│   ├── index.html               # Main dashboard UI HTML
│   ├── css/
│   │   └── style.css            # Dark glassmorphism styles & animations
│   └── js/
│       ├── app.js               # Global state & init
│       ├── chat.js              # Chat UI & markdown rendering
│       ├── curriculum.js        # Syllabus modal & interactive quiz
│       └── github.js            # GitHub widget & commit check
└── README.md                    # Project documentation & tutorial
```

---

## 🚀 Technical Run Tutorial (Step-by-Step)

Prerequisites:
- **Python 3.10+** terinstal di sistem.
- **Web Browser Modern** (Chrome, Firefox, Edge).
- **Google Gemini API Key** (Dapat diperoleh gratis di [Google AI Studio](https://aistudio.google.com/)).

---

### Step 1: Clone Repository & Change Directory
```bash
git clone https://github.com/alyaanaazz/portfolio.git
cd hacktiv8
```

---

### Step 2: Set Up Environment Variables (.env)
Buka file `backend/.env` (atau buat dari `backend/.env.example`) dan isi kunci API kamu:

```env
GEMINI_API_KEY=your_API_key
GITHUB_TOKEN=your_token
DEFAULT_GITHUB_USERNAME=your_username
DATABASE_URL=sqlite:///./trackmate.db
```

---

### Step 3: Install Dependencies
Jalankan perintah berikut untuk menginstal dependensi Python yang dibutuhkan:

```bash
cd backend
python -m pip install -r requirements.txt
```

---

### Step 4: Jalankan Server FastAPI Backend
Pastikan kamu berada di dalam folder `backend` terlebih dahulu:

```bash
cd backend
python main.py
```
atau menggunakan `uvicorn`:
```bash
cd backend
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
*(Atau jika dari root folder project: `uvicorn backend.main:app --reload`)*


Server backend akan berjalan secara lokal di: `http://127.0.0.1:8000`

> 💡 **Dokumentasi API Interactive (Swagger UI):**  
> Akses `http://127.0.0.1:8000/docs` di browser untuk menguji seluruh endpoint API secara langsung.

---

### Step 5: Buka Frontend Web UI

Server FastAPI sudah terkonfigurasi untuk menyajikan frontend secara otomatis!
Cukup buka browser dan akses:

👉 **`http://127.0.0.1:8000`**

(Atau kamu juga bisa membuka file `frontend/index.html` secara langsung di browser).

---

## 🧪 Menguji Fitur-Fitur Utama (Testing Guide)

1. **Menguji AI Chat Mentor:**
   - Ketik pertanyaan seperti: *"Jelaskan konsep OOP Class di Python!"* atau klik tombol pill cepat.
   - Perhatikan respons ramah dari Mentor TrackMate beserta contoh kode berformat markdown.

2. **Menguji GitHub Commit Checker:**
   - Di sidebar kiri, masukkan username `alyaanaazz` ( default).
   - Klik tombol **"Cek Commit"**.
   - Sistem akan memanggil GitHub REST API untuk memeriksa aktivitas commit hari ini dan memberikan reward +15 XP jika terdeteksi.

3. **Menguji Interactive Daily Quiz:**
   - Klik tombol **"Kuis Singkat"** di kanan atas header chat.
   - Modal kuis akan terbuka, dan Gemini akan menavigasi pertanyaan sesuai topik aktif (misal *Python Basics & OOP*).
   - Pilih salah satu jawaban. Jika benar, kamu mendapatkan +25 XP dan penjelasan instan!

4. **Ganti Topik Silabus:**
   - Klik tombol **"Silabus"** atau **"Ganti"** pada widget Topik Aktif.
   - Pilih topik lain seperti *FastAPI & RESTful APIs*. Topik aktif dan konteks percakapan bot akan otomatis disesuaikan.

---

## 🖼️ User Interface Highlights

- **Dark Glassmorphism UI**: Tampilan modern dengan perpaduan latar belakang obsidian, blur transparan, dan aksen warna gradien indigo-pink.
- **Metric Cards**: Menampilkan XP Poin dan Coding Streak secara real-time.
- **Markdown & Syntax Highlighting**: Jawaban kode dari LLM diformat dengan jelas menggunakan font *JetBrains Mono*.

---

## 📄 Deliverables

- **URL Repositori GitHub**: [https://github.com/alyaanaazz/portfolio](https://github.com/alyaanaazz/portfolio)
- **Screenshots User Interface**: *(Terlampir pada repositori)*

---

*Dikembangkan untuk Final Project: AI Productivity and AI API Integration for Developers.*
