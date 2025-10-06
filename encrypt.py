from Cryptodome.Cipher import AES

from Cryptodome.Random import get_random_bytes
from pydub import AudioSegment

# ====== إعداد المفتاح ======

key = b"this_is_16_bytes"  # 16 بايت (AES-128)

# ====== تحميل الملف الصوتي ======
input_file = "tar_re.wav"   
audio = AudioSegment.from_file(input_file, format="wav")
raw_data = audio.raw_data

# ====== التشفير ======
cipher = AES.new(key, AES.MODE_EAX)
ciphertext, tag = cipher.encrypt_and_digest(raw_data)

with open("encrypted_audio.bin", "wb") as f:
    f.write(cipher.nonce + tag + ciphertext)
print("✅ تم حفظ الملف المشفر: encrypted_audio.bin")

# ffmpeg -i uo.wav -acodec pcm_s16le -ar 44100 uo_re.wav
