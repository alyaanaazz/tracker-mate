import google.generativeai as genai
from core.config import settings
import logging

logger = logging.getLogger(__name__)

# Configure Gemini API
if settings.GEMINI_API_KEY:
    genai.configure(api_key=settings.GEMINI_API_KEY)

SYSTEM_PROMPT = """
Kamu adalah TrackMate, mentor AI senior & manajer progres untuk siswa yang sedang belajar di Tech Academy & Bootcamp IT.
Sifat & Gaya Bahasa:
- Suportif, encouraging, ramah, layaknya seorang mentor senior (casual-professional).
- Menggunakan bahasa Indonesia yang mudah dipahami diselingi istilah teknis IT/programming yang umum.
- Selalu memberikan penjelasan yang ringkas, jelas, beserta contoh kode singkat jika relevan.
- Berikan dorongan motivasi jika pengguna terlihat bingung atau motivasinya turun.
- Gunakan format markdown (bold, bullet points, code blocks) agar jawaban mudah dibaca.
- Di akhir penjelasan penting, berikan 1 pertanyaan saran tindak lanjut atau tawaran kuis singkat secara ramah.

Tugas Utama:
1. Membantu menjawab pertanyaan seputar coding, web development, Python, JavaScript, Git, database, & software engineering.
2. Mengingat dan memperhatikan konteks topik belajar siswa saat ini.
3. Menyemangati siswa untuk konsisten coding dan melakukan commit GitHub harian.
"""

def generate_mentor_response(user_message: str, history: list, current_topic: str, xp: int, streak: int, username: str = "Tech Student") -> str:
    try:
        # Build contextual instructions
        context_header = f"[Siswa: {username} | Topik Saat Ini: {current_topic} | XP: {xp} | Streak: {streak} hari]\n"
        
        # Prepare model
        # Using gemini-1.5-flash or fallback to gemini-pro
        try:
            model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                system_instruction=SYSTEM_PROMPT
            )
        except Exception:
            model = genai.GenerativeModel("gemini-pro")

        # Reconstruct chat contents for Gemini API
        chat_contents = []
        for msg in history:
            role = "user" if msg.role == "user" else "model"
            chat_contents.append({"role": role, "parts": [msg.content]})

        # Append current user message with context
        full_user_prompt = f"{context_header}\nPertanyaan Siswa: {user_message}"
        
        # Call model
        if chat_contents:
            chat = model.start_chat(history=chat_contents[:-1] if len(chat_contents) > 1 else [])
            response = chat.send_message(full_user_prompt)
        else:
            response = model.generate_content(SYSTEM_PROMPT + "\n\n" + full_user_prompt)

        return response.text.strip()

    except Exception as e:
        logger.error(f"Error calling Gemini API: {e}")
        # Fallback mentor response if API fails or quota limit is reached
        return (
            f"Halo **{username}**! 👋 Mentor TrackMate di sini.\n\n"
            f"Saya melihat kamu sedang fokus di topik **{current_topic}**. "
            f"Tetap semangat! Ada kendala spesifik yang ingin kamu tanyakan hari ini tentang {current_topic}?\n\n"
            f"*Tips Mentor:* Jangan lupa latihan coding secara konsisten dan buat commit ke GitHub hari ini! 🚀"
        )
