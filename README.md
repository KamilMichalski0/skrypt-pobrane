# Downloads Organizer 📁

Automatyczny skrypt Python do organizacji folderu "Pobrane" według kategorii plików.

## Funkcje ✨

- **Automatyczna kategoryzacja** - sortuje pliki według rozszerzeń do 8 kategorii + "Inne"
- **Tryb testowy** (`--dry-run`) - podgląd zmian bez faktycznego przenoszenia
- **Obsługa duplikatów** - dodaje numery do nazw (plik_1.txt, plik_2.txt)
- **Filtrowanie świeżych plików** - domyślnie pomija pliki z ostatniego dnia
- **Emoji w wyjściu** - czytelne i kolorowe komunikaty
- **Obsługa błędów** - bezpieczne przenoszenie z raportowaniem problemów

## Kategorie plików 📂

| Kategoria | Rozszerzenia |
|-----------|--------------|
| **Dokumenty** | pdf, doc, docx, txt, xls, xlsx, ppt, pptx |
| **Obrazy** | jpg, jpeg, png, gif, bmp, svg, webp |
| **Wideo** | mp4, avi, mkv, mov, wmv, flv |
| **Muzyka** | mp3, wav, flac, aac, ogg, wma |
| **Archiwa** | zip, rar, 7z, tar, gz |
| **Programy** | exe, msi, deb, rpm, dmg |
| **Kod** | py, js, html, css, java, cpp, php |
| **Dane** | json, xml, sql, csv, db |
| **Inne** | pozostałe rozszerzenia |

## Instalacja 🔧

1. Sklonuj lub pobierz skrypt:
```bash
wget https://github.com/user/downloads-organizer/raw/main/downloads_organizer.py
```

2. Nadaj uprawnienia wykonania:
```bash
chmod +x downloads_organizer.py
```

## Użycie 🚀

### Podstawowe użycie

```bash
# Organizuj domyślny folder pobrane
python3 downloads_organizer.py

# Organizuj konkretny folder
python3 downloads_organizer.py /path/to/downloads

# Tryb testowy (podgląd bez zmian)
python3 downloads_organizer.py --dry-run

# Uwzględnij świeże pliki
python3 downloads_organizer.py --include-recent

# Ustaw próg świeżości na 3 dni
python3 downloads_organizer.py --recent-days 3
```

### Opcje CLI

| Opcja | Opis |
|-------|------|
| `path` | Ścieżka do folderu (opcjonalne, auto-wykrycie) |
| `--dry-run` | Tryb testowy - pokaż co zostanie zrobione |
| `--include-recent` | Uwzględnij świeże pliki (domyślnie pomijane) |
| `--recent-days N` | Ile dni to "świeże pliki" (domyślnie 1) |

### Przykłady

```bash
# Podstawowa organizacja z podglądem
python3 downloads_organizer.py --dry-run

# Organizacja wszystkich plików (łącznie ze świeżymi)
python3 downloads_organizer.py --include-recent

# Organizacja z ustawieniem świeżości na 7 dni
python3 downloads_organizer.py --recent-days 7 --include-recent

# Organizacja konkretnego folderu
python3 downloads_organizer.py ~/Pobrane --dry-run
```

## Przykładowe wyjście 📋

```
📁 Organizowanie folderu: /home/user/Downloads
🧪 TRYB TESTOWY - nie będą wykonywane żadne zmiany
✓ dokument.pdf -> Dokumenty/dokument.pdf
✓ zdjecie.jpg -> Obrazy/zdjecie.jpg
✓ program.exe -> Programy/program.exe
⏭️ Pominięto (świeży plik): nowy_plik.txt

📊 PODSUMOWANIE
✅ Przeniesiono 42 plików:
   • Dokumenty: 15 plików
   • Obrazy: 12 plików
   • Programy: 8 plików
   • Archiwa: 4 pliki
   • Kod: 3 pliki
```

## Wymagania systemowe 💻

- **Python 3.6+**
- **Moduły standardowe**: pathlib, argparse, shutil, datetime
- **System**: Windows, macOS, Linux

## Bezpieczeństwo 🛡️

- **Tryb testowy** - zawsze testuj przed faktyczną organizacją
- **Obsługa błędów** - skrypt nie uszkodzi plików przy błędach
- **Backup** - zalecane utworzenie kopii zapasowej przed pierwszym użyciem
- **Duplikaty** - automatyczne rozwiązywanie konfliktów nazw

## Struktura kodu 🏗️

```python
class DownloadsOrganizer:
    def __init__(self, downloads_path=None, dry_run=False)
    def get_file_category(self, file_path) -> str
    def create_category_folder(self, category) -> Path
    def handle_duplicate(self, source_path, dest_folder) -> Path
    def move_file(self, file_path, category)
    def organize(self, skip_recent_files=True, recent_days=1)
    def print_summary(self)
```

## FAQ ❓

**Q: Co się stanie z istniejącymi folderami w Downloads?**
A: Skrypt pomija foldery i organizuje tylko pliki.

**Q: Czy mogę dodać własne kategorie?**
A: Tak, edytuj słownik `FILE_CATEGORIES` w kodzie.

**Q: Co z plikami bez rozszerzenia?**
A: Trafiają do kategorii "Inne".

**Q: Czy skrypt usunie oryginalne pliki?**
A: Nie, pliki są przenoszone (move), nie kopiowane ani usuwane.

## Licencja 📄

MIT License - możesz swobodnie używać, modyfikować i dystrybuować.

---

**Autor**: AI Assistant
**Wersja**: 1.0
**Ostatnia aktualizacja**: Wrzesień 2025