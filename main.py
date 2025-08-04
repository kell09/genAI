import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables dari file .env
load_dotenv()

# Konfigurasi API key Gemini
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Inisialisasi model
model = genai.GenerativeModel('gemini-1.5-flash')

def main():
    """Fungsi utama untuk menjalankan chatbot interaktif dengan memori."""
    print("🤖 Gemini AI Chat Bot")
    print("Ketik 'exit' untuk keluar\n")
    
    # --- Kode yang ditambahkan untuk membuat sesi chat ---
    # Mulai sesi chat. Riwayat percakapan akan disimpan di dalam objek `chat`.
    chat = model.start_chat(history=[])
    
    while True:
        user_input = input("Anda: ")
        
        if user_input.lower() == 'exit':
            print("Terima kasih! Sampai jumpa!")
            break
            
        try:
            # Mengirim input ke sesi chat, bukan langsung ke model.
            # Objek `chat` secara otomatis akan menyertakan riwayat percakapan sebelumnya.
            response = chat.send_message(user_input)
            print(f"Gemini: {response.text}\n")
        except Exception as e:
            print(f"Terjadi error: {e}\n")
            
if __name__ == "__main__":
    main()