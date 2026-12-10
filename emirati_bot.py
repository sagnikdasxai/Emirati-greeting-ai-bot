# My First AI & Emirati Language Project - Created on Dec 9, 2026
# Future Dubai DMCC & DIFC CEO

emirati_dictionary = {
    "hello": "Marhaba (مرحبا) - স্বাগতম",
    "how are you": "Shlonak (شلونك) - কেমন আছো?",
    "thank you": "Shukran / Mashkoor (مشكور) - ধন্যবাদ",
    "lets go": "Yalla (يلا) - চলো যাই",
    "everything is good": "Kullu Tamam (كله تمام) - সবকিছু দারুণ আছে"
}

print("=== Marhaba! Welcome to Emirati AI Greeting Bot ===")
for english, emirati in emirati_dictionary.items():
    print(f"English: {english.title()}  -->  Emirati Arabic: {emirati}")


# Emirati & Gulf AI Dialect Bot - Version 2.0 (Interactive)
# Created by Future Dubai DMCC & DIFC CEO - Dec 10, 2026

emirati_phrases = {
    "1": ("Marhaba Ya Akhi (مرحبا يا أخي)", "স্বাগতম হে আমার ভাই"),
    "2": ("Shlonak? (شلونك؟)", "কেমন আছো? (খাঁটি এমিরাতি)"),
    "3": ("Bikhair, Alhamdulillah (بخير، الحمد لله)", "আল্লাহর রহমতে ভালো আছি"),
    "4": ("Tafaddal (تفضل)", "দয়া করে আসুন / নিন"),
    "5": ("Mashkoor Ma Qassart (مشكور ما قصرت)", "অসংখ্য ধন্যবাদ, দারুণ সাহায্য করেছেন")
}

print("=== Marhaba! Welcome to Emirati AI Assistant v2.0 ===")
user_name = input("Enter your name (আপনার নাম লিখুন): ")
print(f"\nMarhaba Ya {user_name}! Shlonak? (স্বাগতম {user_name}, কেমন আছেন?)\n")

print("Choose a number (1 to 5) to learn an Emirati phrase:")
for key, value in emirati_phrases.items():
    print(f"{key}. {value[1]}")

choice = input("\nType 1, 2, 3, 4, or 5: ")
if choice in emirati_phrases:
    arabic, meaning = emirati_phrases[choice]
    print(f"\nEmirati Arabic: {arabic}")
    print(f"Meaning: {meaning}")
else:
    print("\nYalla! Please run again and choose between 1 to 5.")
