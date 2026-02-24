# -*- coding: utf-8 -*-
"""
Speech to Sign Language Module
وحدة تحويل الكلام إلى لغة الإشارة
"""
import os
import sys
import cv2
import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
from config import SIGN_IMAGES_BASE_DIR

sys.stdout.reconfigure(encoding='utf-8')

class SpeechToSignApp:
    """GUI Application for Speech to Sign Language Translation"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.root = tk.Tk()
        self.root.title("نظام تحويل الكلام إلى لغة الإشارة")
        self.root.geometry("400x200")
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup GUI components"""
        # Title
        title_label = tk.Label(
            self.root, 
            text="نظام تحويل الكلام إلى لغة الإشارة", 
            font=("Arial", 16)
        )
        title_label.pack(pady=10)
        
        # Talk button
        self.talk_button = tk.Button(
            self.root, 
            text="تحدث", 
            command=self._on_talk, 
            font=("Arial", 14), 
            bg="lightblue", 
            fg="white"
        )
        self.talk_button.pack(pady=20)
        
        # Status label
        self.status_label = tk.Label(
            self.root, 
            text="اضغط على الزر للتحدث", 
            font=("Arial", 12), 
            fg="gray"
        )
        self.status_label.pack()
    
    def _recognize_speech(self):
        """Recognize speech from microphone"""
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source)
            audio = self.recognizer.listen(source)
            
            try:
                text = self.recognizer.recognize_google(audio, language="en-US")
                print(f"Recognized: {text}")
                return text.strip().lower()
            except sr.UnknownValueError:
                messagebox.showerror("خطأ", "لم أتمكن من فهم الكلام.")
                return None
            except sr.RequestError as e:
                messagebox.showerror("خطأ", f"خطأ في الخدمة: {e}")
                return None
    
    def _display_sign_image(self, word):
        """Display sign language image for word"""
        word_dir = os.path.join(SIGN_IMAGES_BASE_DIR, word)
        
        if not os.path.exists(word_dir):
            messagebox.showerror("خطأ", f"لا توجد صورة للكلمة: {word}")
            return
        
        # Get first image in directory
        images = [f for f in os.listdir(word_dir) 
                 if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        
        if not images:
            messagebox.showerror("خطأ", f"لا توجد صور للكلمة: {word}")
            return
        
        image_path = os.path.join(word_dir, images[0])
        img = cv2.imread(image_path)
        
        if img is None:
            messagebox.showerror("خطأ", "فشل في قراءة الصورة")
            return
        
        cv2.imshow(f"Sign: {word}", img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    def _on_talk(self):
        """Handle talk button click"""
        self.status_label.config(text="جارٍ الاستماع...")
        self.root.update()
        
        spoken_word = self._recognize_speech()
        
        if spoken_word is None:
            self.status_label.config(text="لم يتم التعرف على الكلام")
            return
        
        self.status_label.config(text=f"تم التعرف على: {spoken_word}")
        
        if spoken_word.lower() == "exit":
            self.root.quit()
            return
        
        self._display_sign_image(spoken_word)
    
    def run(self):
        """Run the application"""
        self.root.mainloop()


def main():
    """Main entry point"""
    app = SpeechToSignApp()
    app.run()


if __name__ == "__main__":
    main()
