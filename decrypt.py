# ffmpeg -i uo.wav -acodec pcm_s16le -ar 44100 uo_re.wav
import os
from tkinter import Tk, Button, Label, filedialog, messagebox
from Cryptodome.Cipher import AES
from pydub import AudioSegment


# ====== الإعدادات العامة ======
KEY = b"this_is_16_bytes"  # مفتاح AES (16 بايت)


# ====== دوال التشفير ======
def encrypt_audio():
    file_path = filedialog.askopenfilename(filetypes=[("WAV files", "*.wav")])
    if not file_path:
        return

    try:
        # قراءة الملف
        audio = AudioSegment.from_file(file_path, format="wav")
        raw_data = audio.raw_data

        # التشفير
        cipher = AES.new(KEY, AES.MODE_EAX)
        ciphertext, tag = cipher.encrypt_and_digest(raw_data)

        # حفظ الملف المشفر
        out_file = os.path.splitext(file_path)[0] + "_encrypted.bin"
        with open(out_file, "wb") as f:
            f.write(cipher.nonce + tag + ciphertext)

        messagebox.showinfo("تم التشفير", f" تم حفظ الملف المشفر:\n{out_file}")

    except Exception as e:
        messagebox.showerror("خطأ", f"حدث خطأ أثناء التشفير:\n{e}")


# ====== دوال فك التشفير ======
def decrypt_audio():
    file_path = filedialog.askopenfilename(filetypes=[("BIN files", "*.bin")])
    if not file_path:
        return

    try:
        # قراءة الملف المشفر
        with open(file_path, "rb") as f:
            nonce = f.read(16)
            tag = f.read(16)
            ciphertext = f.read()

        # فك التشفير
        cipher_dec = AES.new(KEY, AES.MODE_EAX, nonce=nonce)
        decrypted_data = cipher_dec.decrypt_and_verify(ciphertext, tag)

        # إنشاء ملف صوتي
        decrypted_audio = AudioSegment(
            data=decrypted_data,
            sample_width=2,
            frame_rate=44100,
            channels=1
        )
       

        out_file = os.path.splitext(file_path)[0] +"_decrypted.wav"
        decrypted_audio.export(out_file, format="wav")

        messagebox.showinfo("تم فك التشفير", f" تم استعادة الملف:\n{out_file}")

    except Exception as e:
        messagebox.showerror("خطأ", f" حدث خطأ أثناء فك التشفير:\n{e}")


# ====== واجهة المستخدم ======
root = Tk()
root.title(" تشفير / فك تشفير الملفات الصوتية (AES)")
root.geometry("700x400")

Label(root, text="اختر العملية:", font=("Arial", 14)).pack(pady=20)

Button(root, text=" تشفير ملف صوتي", font=("Arial", 12), command=encrypt_audio).pack(pady=10)
Button(root, text=" فك تشفير ملف صوتي", font=("Arial", 12), command=decrypt_audio).pack(pady=10)

root.mainloop()
