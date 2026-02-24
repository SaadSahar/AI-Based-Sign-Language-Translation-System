# -*- coding: utf-8 -*-
"""
Main Entry Point
نقطة الدخول الرئيسية لنظام ترجمة لغة الإشارة
"""
import sys

def show_menu():
    """Display main menu"""
    print("\n" + "=" * 50)
    print("  نظام ترجمة لغة الإشارة ثنائي الاتجاه")
    print("  AI-Based Sign Language Translation System")
    print("=" * 50)
    print("\nاختر العملية:")
    print("1. جمع بيانات التدريب (Collect Training Data)")
    print("2. استخراج المعالم (Extract Features)")
    print("3. تدريب النموذج (Train Model)")
    print("4. التعرف على الإشارات (Recognize Signs)")
    print("5. تحويل الكلام إلى إشارة (Speech to Sign)")
    print("0. خروج (Exit)")
    print("-" * 50)


def main():
    """Main entry point"""
    while True:
        show_menu()
        choice = input("\nأدخل اختيارك: ").strip()
        
        if choice == '1':
            print("\nبدء جمع البيانات...")
            from collect_data import collect_data
            collect_data()
        
        elif choice == '2':
            print("\nبدء استخراج المعالم...")
            from extract_features import extract_features
            extract_features()
        
        elif choice == '3':
            print("\nبدء تدريب النموذج...")
            from train_model import train_model
            train_model()
        
        elif choice == '4':
            print("\nبدء التعرف على الإشارات...")
            from recognize_signs import recognize_signs
            recognize_signs()
        
        elif choice == '5':
            print("\nبدء تحويل الكلام إلى إشارة...")
            from speech_to_sign import main as speech_main
            speech_main()
        
        elif choice == '0':
            print("\nشكراً لاستخدام النظام!")
            break
        
        else:
            print("\nاختيار غير صحيح، حاول مرة أخرى.")


if __name__ == "__main__":
    main()
