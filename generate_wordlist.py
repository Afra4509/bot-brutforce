#!/usr/bin/env python3
"""
Targeted Wordlist Generator - SMAN 2 Kota Pasuruan
Password Policy:
  - Minimal 8 karakter
  - Minimal 1 angka
  - Minimal 1 huruf kecil
  - Minimal 1 huruf besar
  - Minimal 1 karakter spesial (*, -, #, @, !, dll)
"""

import itertools

OUTPUT_FILE = "passwords_targeted.txt"

# ── Kata dasar yang relevan ───────────────────────────────────────────────────
BASES = [
    # Identitas sekolah
    "smadapas", "SmadaPas", "Smadapas", "SMADAPAS",
    "smada", "Smada", "SMADA",
    "sman2", "Sman2", "SMAN2",
    "sman2pas", "Sman2pas", "Sman2Pas", "SMAN2PAS",
    "sman2pasuruan", "Sman2Pasuruan", "SMAN2PASURUAN",
    "smaduapas", "SmaDuaPas",
    "pasuruan", "Pasuruan", "PASURUAN",
    "kotapasuruan", "KotaPasuruan",
    "sman2kotapasuruan", "Sman2KotaPasuruan",
    # Nama admin
    "Ajiansyah", "ajiansyah", "AJIANSYAH",
    "AjiAnsyah", "ajiAnsyah",
    "Aji", "aji", "AJI",
    "Ansyah", "ansyah",
    "admin", "Admin", "ADMIN",
    # Sistem
    "moodle", "Moodle", "MOODLE",
    "elearning", "Elearning", "ELEARNING",
    "sekolah", "Sekolah",
    "xii", "XII",
    "smh", "Smh",   # sm@d@seH@t hint
]

# ── Angka suffix ──────────────────────────────────────────────────────────────
NUM_SUFFIXES = [
    "1", "2", "12", "21", "123", "1234", "12345", "123456",
    "2024", "2025", "2023", "2022",
    "24", "25", "23",
    "0", "00", "007",
]

# ── Karakter spesial ──────────────────────────────────────────────────────────
SPECIALS = ["@", "!", "#", "*", "-", "_", ".", "&", "$"]

# ── Spesial di berbagai posisi ────────────────────────────────────────────────
def meets_policy(pwd: str) -> bool:
    """Cek apakah password memenuhi semua aturan."""
    if len(pwd) < 8:
        return False
    has_digit   = any(c.isdigit() for c in pwd)
    has_lower   = any(c.islower() for c in pwd)
    has_upper   = any(c.isupper() for c in pwd)
    has_special = any(not c.isalnum() for c in pwd)
    return has_digit and has_lower and has_upper and has_special


passwords = set()

def add(p: str):
    if meets_policy(p):
        passwords.add(p)

# ── 1. Kombinasi: Base + Spesial + Angka ─────────────────────────────────────
print("[*] Generating base+special+num combinations...")
for base in BASES:
    for sp in SPECIALS:
        for num in NUM_SUFFIXES:
            add(f"{base}{sp}{num}")       # SmadaPas@2024
            add(f"{base}{num}{sp}")       # SmadaPas2024@
            add(f"{sp}{base}{num}")       # @SmadaPas2024
            add(f"{base}{sp}{num}!")      # SmadaPas@2024!
            add(f"{base.capitalize()}{sp}{num}")
            add(f"{base.upper()[:4]}{sp}{base.lower()[4:]}{num}")  # SMAD@pas2024

# ── 2. Base + Spesial + Base (gabungan) ──────────────────────────────────────
print("[*] Generating dual-base combinations...")
MINI_BASES = ["smada", "Smada", "sman2", "Sman2", "pas", "Pas",
              "admin", "Admin", "aji", "Aji", "2024", "2025"]
for b1 in BASES[:16]:   # batasi agar tidak terlalu besar
    for sp in SPECIALS:
        for b2 in MINI_BASES:
            add(f"{b1}{sp}{b2}")          # Smadapas@admin
            add(f"{b1.capitalize()}{sp}{b2}")

# ── 3. Variasi leet/l33t pada kata kunci utama ───────────────────────────────
print("[*] Generating leet variants...")
LEET_MAP = {"a": "@", "e": "3", "i": "1", "o": "0", "s": "$"}

def leet(word: str) -> str:
    return "".join(LEET_MAP.get(c.lower(), c) for c in word)

leet_bases = [
    "SmadaPasuruan", "smadapasuruan", "Smadapas",
    "Ajiansyah", "ajiansyah", "admin", "Admin",
    "Sekolah", "sekolah", "moodle", "Moodle",
]
for lb in leet_bases:
    lt = leet(lb)
    for num in NUM_SUFFIXES:
        add(f"{lt}{num}")
        add(f"{lt}@{num}")
        add(f"{lt}#{num}")
        add(f"{lt}!{num}")
        add(f"{lt.capitalize()}{num}")
    # Variasi campuran
    add(f"{lt.capitalize()}@2024")
    add(f"{lt}@2024!")

# ── 4. Password spesifik dari hint user ──────────────────────────────────────
print("[*] Adding specific hints...")
SPECIFIC = [
    # Dari hint "sm@d@seH@t"
    "sm@d@seH@t", "Sm@d@seH@t", "SM@D@SeH@t",
    "sm@d@seh@t", "Sm@d@Seh@t",
    "sm@d@seHat1", "Sm@d@seHat1",
    # Hint "Admin@123" pattern
    "Admin@123", "Admin@1234", "Admin@2024", "Admin@2025",
    "Admin@12345", "Admin!123", "Admin#123",
    "ADMIN@123", "admin@123", "Admin@sman2",
    "Admin@smada", "Admin@Smada", "Admin@SmadaPas",
    # Hint "Smada admin" pattern
    "Smada@Admin", "smada@admin1", "Smada_Admin1",
    "SmadaAdmin@1", "SmadaAdmin!1",
    # Variasi smadapas
    "Smadapas@1", "Smadapas@12", "Smadapas@123",
    "Smadapas@2024", "Smadapas@2025", "Smadapas!2024",
    "SmadaPas@123", "SmadaPas@2024", "SmadaPas!123",
    "SmadaPas#123", "SmadaPas*123", "SmadaPas-123",
    "smadapas@2024", "smadapas@123",
    # Variasi sman2
    "Sman2@123", "Sman2@2024", "Sman2!2024",
    "Sman2Pas@1", "Sman2Pas@123", "Sman2Pas@2024",
    "Sman2pas@123", "Sman2pas@2024",
    "SMAN2@123", "SMAN2@2024",
    # Variasi pasuruan
    "Pasuruan@123", "Pasuruan@2024", "Pasuruan!2024",
    "KotaPas@123", "KotaPas@2024",
    # Variasi Ajiansyah
    "Ajiansyah@1", "Ajiansyah@123", "Ajiansyah@2024",
    "Ajiansyah!123", "Ajiansyah#123", "Ajiansyah*1",
    "Ajiansyah_123", "Ajiansyah-123",
    "Aji@nsyah1", "aji@nsyah1", "AJI@nsyah1",
    # Pola umum sekolah
    "Sekolah@123", "Sekolah@2024",
    "Moodle@123", "Moodle@2024",
    "Elearning@1", "Elearning@123", "Elearning@2024",
    "GuruAdmin@1", "GuruAdmin@123",
    "Kepala@2024", "Kepala@123",
    # Kombinasi angka spesifik
    "Smada@21", "Smada@2125", "Sman@2pas1",
    "P@ssword1", "P@sswor d1", "P@ssw0rd",
    "Suchman@21", "Suchman@2024", "Suchman@123",  # credential lama yang mungkin mirip
    # Password musim
    "Winter@2024", "Summer@2024",
    "12SmadaPas!", "12SmadaPas@", "12SmadaPas#",
    "SmadaXII@1", "SmadaXII@2024", "SmadaXII!2024",
    # Singkatan kreatif
    "S2KP@2024",   # Sman 2 Kota Pasuruan
    "S2KP@123",
    "SM2KP@2024",
    "Sm2Kp@2024",
]

for pwd in SPECIFIC:
    add(pwd)

# ── 5. Kombinasi tahun + variasi case ─────────────────────────────────────────
print("[*] Generating year-based patterns...")
YEARS = ["2024", "2025", "2023", "2022"]
WORDS_FOR_YEAR = ["Smada", "SmadaPas", "Sman2", "Sman2Pas", "Pasuruan",
                  "Admin", "Ajiansyah", "Aji", "Moodle", "Elearning"]
for word in WORDS_FOR_YEAR:
    for yr in YEARS:
        for sp in ["@", "!", "#", "-", "_"]:
            add(f"{word}{sp}{yr}")
            add(f"{word}{yr}{sp}")
            add(f"{sp}{word}{yr}")

# ── Selesai ───────────────────────────────────────────────────────────────────
# Filter sekali lagi
passwords = {p for p in passwords if meets_policy(p)}

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    for pwd in sorted(passwords):
        f.write(pwd + "\n")

print(f"\n[+] Total  : {len(passwords)} passwords")
print(f"[+] Output : {OUTPUT_FILE}")
print("[+] Semua password sudah memenuhi policy (8+ char, digit, upper, lower, special)")
