import os
import speech_recognition as sr
import cv2
import tkinter as tk
from tkinter import messagebox

# 1. تهيئة Recognizer للكشف عن الكلام
recognizer = sr.Recognizer()

# 2. تحديد المسار الأساسي للمجلدات التي تحتوي على الصور
BASE_DIR = "D:\\img\\si"
import sys
sys.stdout.reconfigure(encoding='utf-8')
# 3. دالة لتحويل الكلام إلى نص
def recognize_speech():
    with sr.Microphone() as source:
        # استماع إلى الصوت من الميكروفون
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio, language="en-US")  # اللغة العربية
            print(f"تم التعرف على: {text}")  # طباعة النص للتوضيح
            return text.strip()
        except sr.UnknownValueError:
            messagebox.showerror("خطأ", "عذرًا، لم أتمكن من فهم الكلام.")
            return None
        except sr.RequestError as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء الطلب: {e}")
            return None

# 4. دالة للبحث عن الصورة المناسبة وعرضها
def display_image_for_word(word):
    word_dir = os.path.join(BASE_DIR, word)
    if not os.path.exists(word_dir):
        messagebox.showerror("خطأ", f"لم يتم العثور على مجلد للكلمة: {word}")
        return

    # الحصول على أول صورة في المجلد
    images = [f for f in os.listdir(word_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    if not images:
        messagebox.showerror("خطأ", f"لم يتم العثور على صور للكلمة: {word}")
        return

    image_path = os.path.join(word_dir, images[0])
    print(f"مسار الصورة: {image_path}")  # طباعة المسار للتحقق

    # قراءة الصورة باستخدام OpenCV
    img = cv2.imread(image_path)
    if img is None:
        messagebox.showerror("خطأ", f"لم يتمكن النظام من قراءة الصورة: {image_path}")
        return

    # عرض الصورة باستخدام OpenCV
    cv2.imshow("Sign Language Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# 5. دالة للتعامل مع الضغط على الزر
def on_button_click():
    # عرض رسالة توضح أن النظام يستمع
    status_label.config(text="جارٍ الاستماع...")
    root.update()

    # التعرف على الكلام
    spoken_word = recognize_speech()

    if spoken_word is None:
        status_label.config(text="لم يتم التعرف على الكلام.")
        return

    # تحديث حالة الواجهة بناءً على الكلمة المنطوقة
    status_label.config(text=f"تم التعرف على: {spoken_word}")

    # الخروج إذا قيلت كلمة "خروج"
    if spoken_word.lower() == "خروج":
        root.quit()
        return

    # عرض الصورة المقابلة للكلمة
    display_image_for_word(spoken_word)

# 6. إنشاء الواجهة الرسومية
root = tk.Tk()
root.title("نظام التعرف على لغة الإشارة")
root.geometry("400x200")

# إضافة عنوان
title_label = tk.Label(root, text="نظام التعرف على لغة الإشارة", font=("Arial", 16))
title_label.pack(pady=10)

# إضافة زر للتحدث
talk_button = tk.Button(root, text="تحدث", command=on_button_click, font=("Arial", 14), bg="lightblue", fg="white")
talk_button.pack(pady=20)

# إضافة وضعية الحالة
status_label = tk.Label(root, text="اضغط على الزر للتحدث", font=("Arial", 12), fg="gray")
status_label.pack()

# تشغيل الواجهة الرسومية
root.mainloop()