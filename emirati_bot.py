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
