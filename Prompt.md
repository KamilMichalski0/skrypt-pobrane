# Prompt dla AI: Skrypt Organizacji Folderu "Pobrane"

Napisz kompletny skrypt Python do automatycznej organizacji folderu "Pobrane", który:

## Główne wymagania:
1. Sortuje pliki według typu (rozszerzenia) do podfolderów
2. Ma tryb testowy (--dry-run) pokazujący co zrobi bez faktycznego przenoszenia
3. Obsługuje duplikaty dodając numery do nazw (plik_1.txt, plik_2.txt)
4. Domyślnie pomija pliki z ostatniego dnia (opcja --include-recent włącza wszystkie)
5. Używa pathlib.Path i argparse dla CLI

## Kategorie plików:
- Dokumenty: pdf, doc, docx, txt, xls, xlsx, ppt, pptx
- Obrazy: jpg, jpeg, png, gif, bmp, svg, webp
- Wideo: mp4, avi, mkv, mov, wmv, flv
- Muzyka: mp3, wav, flac, aac, ogg, wma
- Archiwa: zip, rar, 7z, tar, gz
- Programy: exe, msi, deb, rpm, dmg
- Kod: py, js, html, css, java, cpp, php
- Dane: json, xml, sql, csv, db
- Inne: reszta

## Struktura:
```python
class DownloadsOrganizer:
    def __init__(self, downloads_path=None, dry_run=False)
    def get_file_category(self, file_path) -> str
    def create_category_folder(self, category) -> Path
    def handle_duplicate(self, source_path, dest_folder) -> Path
    def move_file(self, file_path, category)
    def organize(self, skip_recent_files=True, recent_days=1)
    def print_summary(self)

def main():
    # argparse setup
    # create organizer
    # run organize()
```

## CLI argumenty:
- `path` (opcjonalny): ścieżka do folderu
- `--dry-run`: tryb testowy
- `--include-recent`: uwzględnij świeże pliki
- `--recent-days N`: ile dni to "świeże" (domyślnie 1)

## Wyjście z emoji:
```
📁 Organizowanie folderu: /path/to/downloads
✓ dokument.pdf -> Dokumenty/dokument.pdf
⏭️ Pominięto (świeży plik): nowy.txt
📊 PODSUMOWANIE
✅ Przeniesiono 42 plików:
   • Dokumenty: 15 plików
```

## Obsługa błędów:
- Try/except przy move operations
- Sprawdzenie czy folder istnieje
- Zbieranie błędów i pokazanie w podsumowaniu

Kod ma być czytelny, z docstringami, kompatybilny z Python 3.6+, wieloplatformowy.# Prompt dla AI: Skrypt Organizacji Folderu "Pobrane"

Napisz kompletny skrypt Python do automatycznej organizacji folderu "Pobrane", który:

## Główne wymagania:
1. Sortuje pliki według typu (rozszerzenia) do podfolderów
2. Ma tryb testowy (--dry-run) pokazujący co zrobi bez faktycznego przenoszenia
3. Obsługuje duplikaty dodając numery do nazw (plik_1.txt, plik_2.txt)
4. Domyślnie pomija pliki z ostatniego dnia (opcja --include-recent włącza wszystkie)
5. Używa pathlib.Path i argparse dla CLI

## Kategorie plików:
- Dokumenty: pdf, doc, docx, txt, xls, xlsx, ppt, pptx
- Obrazy: jpg, jpeg, png, gif, bmp, svg, webp
- Wideo: mp4, avi, mkv, mov, wmv, flv
- Muzyka: mp3, wav, flac, aac, ogg, wma
- Archiwa: zip, rar, 7z, tar, gz
- Programy: exe, msi, deb, rpm, dmg
- Kod: py, js, html, css, java, cpp, php
- Dane: json, xml, sql, csv, db
- Inne: reszta

## Struktura:
```python
class DownloadsOrganizer:
    def __init__(self, downloads_path=None, dry_run=False)
    def get_file_category(self, file_path) -> str
    def create_category_folder(self, category) -> Path
    def handle_duplicate(self, source_path, dest_folder) -> Path
    def move_file(self, file_path, category)
    def organize(self, skip_recent_files=True, recent_days=1)
    def print_summary(self)

def main():
    # argparse setup
    # create organizer
    # run organize()
```

## CLI argumenty:
- `path` (opcjonalny): ścieżka do folderu
- `--dry-run`: tryb testowy
- `--include-recent`: uwzględnij świeże pliki
- `--recent-days N`: ile dni to "świeże" (domyślnie 1)

## Wyjście z emoji:
```
📁 Organizowanie folderu: /path/to/downloads
✓ dokument.pdf -> Dokumenty/dokument.pdf
⏭️ Pominięto (świeży plik): nowy.txt
📊 PODSUMOWANIE
✅ Przeniesiono 42 plików:
   • Dokumenty: 15 plików
```

## Obsługa błędów:
- Try/except przy move operations
- Sprawdzenie czy folder istnieje
- Zbieranie błędów i pokazanie w podsumowaniu

Kod ma być czytelny, z docstringami, kompatybilny z Python 3.6+, wieloplatformowy.