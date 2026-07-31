import json
import google.generativeai as genai
from core.config import settings
import logging

logger = logging.getLogger(__name__)

BOOTCAMP_CURRICULUM = [
    {
        "id": "html_css",
        "title": "HTML5 & Modern CSS",
        "description": "Dasar struktur web, Flexbox, CSS Grid, & Responsive Web Design",
        "level": "Beginner",
        "modules": ["Semantic HTML", "CSS Flexbox", "CSS Grid", "Responsive Design"]
    },
    {
        "id": "javascript",
        "title": "JavaScript Fundamentals & ES6+",
        "description": "Variabel, Array, Object, Functions, Async/Await, & Fetch API",
        "level": "Beginner - Intermediate",
        "modules": ["DOM Manipulation", "ES6 Features", "Async JavaScript", "API Fetching"]
    },
    {
        "id": "python_oop",
        "title": "Python Basics & OOP",
        "description": "Tipe data, Control flow, Class, Inheritance, & Encapsulation",
        "level": "Intermediate",
        "modules": ["Python Syntax", "OOP Principles", "Modules & Packages", "File Handling"]
    },
    {
        "id": "fastapi_backend",
        "title": "FastAPI & RESTful APIs",
        "description": "Routing, Pydantic, Dependency Injection, & Database ORM",
        "level": "Intermediate - Advanced",
        "modules": ["API Endpoints", "Pydantic Schemas", "SQLAlchemy ORM", "Authentication"]
    },
    {
        "id": "git_github",
        "title": "Git & GitHub Collaboration",
        "description": "Branching, Pull Requests, Merge Conflicts, & CI/CD Pipelines",
        "level": "All Levels",
        "modules": ["Git Commands", "Branching Strategy", "GitHub Workflows", "Open Source"]
    }
]

DEFAULT_QUIZZES = {
    "Python Basics & OOP": {
        "question": "Di Python, keyword apa yang digunakan untuk mewariskan sifat (inheritance) dari parent class ke child class?",
        "options": [
            "class Child(Parent):",
            "class Child inherits Parent:",
            "class Child extends Parent:",
            "class Child implements Parent:"
        ],
        "correct_index": 0,
        "explanation": "Di Python, inheritance ditulis dengan memasukkan parent class di dalam tanda kurung saat mendefinisikan child class: `class Child(Parent):`."
    },
    "FastAPI & RESTful APIs": {
        "question": "Library apa yang digunakan oleh FastAPI secara default untuk validasi data dan serialisasi schema?",
        "options": [
            "Marshmallow",
            "Pydantic",
            "Django Forms",
            "SQLAlchemy"
        ],
        "correct_index": 1,
        "explanation": "FastAPI memanfaatkan Pydantic untuk data validation, settings management, dan automatic OpenAPI docs generation."
    },
    "HTML5 & Modern CSS": {
        "question": "Property CSS mana yang digunakan untuk membuat layout 1 dimensi fleksibel (row/column)?",
        "options": [
            "display: grid;",
            "display: flex;",
            "display: block;",
            "display: inline-table;"
        ],
        "correct_index": 1,
        "explanation": "Flexbox (`display: flex`) dirancang khusus untuk layout 1 dimensi (baris atau kolom)."
    }
}

def generate_quiz_for_topic(topic: str) -> dict:
    if settings.GEMINI_API_KEY:
        try:
            prompt = f"""
            Buatkan 1 soal kuis pilihan ganda singkat tentang topik pemrograman: "{topic}".
            Format jawaban HARUS berupa JSON valid tanpa teks tambahan di luar JSON:
            {{
                "question": "teks pertanyaan dalam Bahasa Indonesia",
                "options": ["pilihan A", "pilihan B", "pilihan C", "pilihan D"],
                "correct_index": 0,
                "explanation": "penjelasan singkat kenapa jawaban tersebut benar"
            }}
            """
            model = genai.GenerativeModel("gemini-1.5-flash")
            res = model.generate_content(prompt)
            clean_json = res.text.strip().replace("```json", "").replace("```", "").strip()
            return json.loads(clean_json)
        except Exception as e:
            logger.error(f"Quiz generation error via Gemini: {e}")

    # Fallback to predefined quiz
    return DEFAULT_QUIZZES.get(topic, {
        "question": f"Apa konsep dasar yang paling penting dipahami ketika mempelajari {topic}?",
        "options": [
            "Memahami sintaks dasar & logika eksekusi",
            "Menghafal seluruh dokumentasi tanpa praktek",
            "Mengabaikan penanganan error (error handling)",
            "Tidak melakukan commit ke version control"
        ],
        "correct_index": 0,
        "explanation": "Memahami konsep dan logika esensial selalu menjadi kunci utama dalam menguasai topik teknis apapun."
    })
