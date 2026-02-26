from random import choice
from time import sleep
from math import ceil
import time
print("Importing sounddevice....")
import sounddevice as sd 
print("Importing WAV....")
import scipy.io.wavfile as wav
print("Importing SR....")
import speech_recognition as sr
print("Importing translator....")
from googletrans import Translator



def banner(text_tp,c=50):
    """
    # Banner function, prints a huge banner like this:
    #==============================================
    #            WELLLCOOMMMMEEEE!!!!
    #==============================================
    """

    #!!ORIGINAL BY MUBAR (YUSA)!!
    if len(text_tp) > c:
        c=len(text_tp)
    print(c*"=")

    print(f"{(
        ceil(
            
                (
                    50-len(text_tp)
                    ) /2
            
            ) # This complex thing is for rounding: 50 - by length of text ( text_tp ) devided by 2, math: round((50-l)/2) where l=length of text ( text_tp ). Then prints that many spaces beofre the text. COOL RIGHT!?
        )*" "}{text_tp}")
    print(c*"=")

words_by_level = {
  "mudah": ["kucing", "anjing", "apel", "susu", "matahari"],
  "sedang": ["pisang", "sekolah", "teman", "jendela", "kuning"],
  "sulit": ["teknologi", "universitas", "informasi", "pengucapan", "imajinasi"]
}
def print_brand():
    print("""
                                                                                
                                                                                
    ████            █    █           █████                                              
   ██      ██████   █    █           █    █                                             
  █        █    █   █    █   █   █   █    █                                             
  ██       █    █   █    █   █   █   █    █                                             
   ██      ██████   ██████   █   █   █████                                              
    ███    █    █   █    █   █   █   █ █                                                
      ██   █    █   █    █   █   █   █  █                                               
       █   █    █   █    █   █   █   █   █     ████ █ █                                 
       █   █    █   █    █   █   █   █    █    █  █ █ █                                 
       █   █    █   █    █   █   █   █    █ ██ █  █ █ █                             
   ████    █    █   █    █   █████   █    █ ██ ████ ███                                 
                                               █      █                                 
                                               █      █                                 
                                               █      █                                 
                                               █    ███                                 
                                                            
          """)

def rws(level=""):
    if not level in ["mudah","sedang","sulit"]:
        level = choice(["mudah","sedang","sulit"])

    return choice(words_by_level[level])

print(rws())


def Main():
    
    SAMPLE_RATE=44100
    DURATION=4
    HAK=3
    score,errors = 0,0  
    print_brand()
    banner("Selamat datang ke Sahur.py!")

    lev=input("Pilih level kesulitan (mudah/sedang/sulit)\n>>> ").strip().lower()

    if not lev in ["mudah","sedang","sulit"]:
        print("Level tidak dipahami, memilih sedang...")
        lev=choice("sedang")

    print(f"\n🟢 Tingkat kesulitan: {lev.capitalize()}")
    print("🧠 Kamu akan melihat sebuah kata dalam Bahasa Inggris. Coba ucapkan terjemahan Bahasa Spanyolnya.")
    time.sleep(2)

    # === Inisialisasi alat ===
    recognizer = sr.Recognizer()
    translator = Translator()

    word_list=words_by_level[lev]

    # === Loop utama game ===
    for word in word_list:
        print(f"\n📣 Kata: {word}")

        # 🎙️ Merekam suara
        print("🎙️ Bicara sekarang...")
        recording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype="int16")
        sd.wait()
        wav.write("output.wav", SAMPLE_RATE, recording)
        print("✅ Rekaman selesai, sedang mengenali...")

        try:
            with sr.AudioFile("output.wav") as source:
                audio = recognizer.record(source)

            recognised = recognizer.recognize_google(audio, language="es").lower()
            print("📝 Kamu bilang:", recognised)

            try:
                translation = translator.translate(word, src="id", dest="es").text.lower()
            except Exception:
                print("⚠️ <Ada masalah dengan layanan terjemahan. Melewatkan kata tanpa mengurangi poin.")
                continue
            print("🔤 Terjemahan:", translation)
             # Membandingkan jawaban
            if recognised == translation:
                score += 1
                print("✅ Benar! +1 poin")
            else:
                errors += 1
                print(f"❌ Kurang tepat. Yang diharapkan: {translation}. Kesalahan: {errors}/{HAK}")

            if errors >= HAK:
                print("\n💀 Game over. Kamu membuat 3 kesalahan.")
                break

        except sr.UnknownValueError:
            errors += 1
            print(f"😕 Suara tidak bisa dikenali. Kesalahan: {errors}/{HAK}")
            if errors >= HAK:
                print("\n💀 Game over. Kamu membuat 3 kesalahan.")
                break

        except sr.RequestError as e:
            print(f"❗ Ada masalah dengan layanan: {e}")
            break

    # === Hasil ===
    print(f"\n🏁 Selamat! Skormu adalah: {score}")
if __name__=="__main__":
    r=Main()
    print(r)