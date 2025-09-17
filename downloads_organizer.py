#!/usr/bin/env python3
"""
Skrypt do automatycznej organizacji folderu "Pobrane"
Sortuje pliki według typu do podfolderów z obsługą duplikatów i świeżych plików.
"""

import argparse
import shutil
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Set


class DownloadsOrganizer:
    """Klasa do organizacji plików w folderze pobrane według kategorii."""

    # Definicja kategorii plików
    FILE_CATEGORIES = {
        'Dokumenty': {'.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'},
        'Obrazy': {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'},
        'Wideo': {'.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv'},
        'Muzyka': {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma'},
        'Archiwa': {'.zip', '.rar', '.7z', '.tar', '.gz'},
        'Programy': {'.exe', '.msi', '.deb', '.rpm', '.dmg'},
        'Kod': {'.py', '.js', '.html', '.css', '.java', '.cpp', '.php'},
        'Dane': {'.json', '.xml', '.sql', '.csv', '.db'}
    }

    def __init__(self, downloads_path=None, dry_run=False):
        """
        Inicjalizacja organizatora.

        Args:
            downloads_path: Ścieżka do folderu pobrane (domyślnie wykrywa automatycznie)
            dry_run: Tryb testowy - tylko pokazuje co zostanie zrobione
        """
        self.dry_run = dry_run
        self.downloads_path = self._get_downloads_path(downloads_path)
        self.moved_files = defaultdict(int)
        self.skipped_files = []
        self.errors = []

    def _get_downloads_path(self, path=None):
        """Określa ścieżkę do folderu pobrane."""
        if path:
            return Path(path)

        # Próba automatycznego wykrycia folderu pobrane
        home = Path.home()
        possible_paths = [
            home / "Downloads",
            home / "Pobrane",
            home / "downloads"
        ]

        for p in possible_paths:
            if p.exists() and p.is_dir():
                return p

        return home / "Downloads"  # Domyślna ścieżka

    def get_file_category(self, file_path: Path) -> str:
        """
        Określa kategorię pliku na podstawie rozszerzenia.

        Args:
            file_path: Ścieżka do pliku

        Returns:
            Nazwa kategorii pliku
        """
        extension = file_path.suffix.lower()

        for category, extensions in self.FILE_CATEGORIES.items():
            if extension in extensions:
                return category

        return 'Inne'

    def create_category_folder(self, category: str) -> Path:
        """
        Tworzy folder dla kategorii jeśli nie istnieje.

        Args:
            category: Nazwa kategorii

        Returns:
            Ścieżka do folderu kategorii
        """
        category_path = self.downloads_path / category

        if not self.dry_run:
            try:
                category_path.mkdir(exist_ok=True)
            except OSError as e:
                self.errors.append(f"Błąd tworzenia folderu {category}: {e}")

        return category_path

    def handle_duplicate(self, source_path: Path, dest_folder: Path) -> Path:
        """
        Obsługuje duplikaty plików dodając numery do nazw.

        Args:
            source_path: Ścieżka źródłowa pliku
            dest_folder: Folder docelowy

        Returns:
            Unikalna ścieżka docelowa
        """
        base_name = source_path.stem
        extension = source_path.suffix
        dest_path = dest_folder / source_path.name

        counter = 1
        while dest_path.exists():
            new_name = f"{base_name}_{counter}{extension}"
            dest_path = dest_folder / new_name
            counter += 1

        return dest_path

    def move_file(self, file_path: Path, category: str):
        """
        Przenosi plik do odpowiedniej kategorii.

        Args:
            file_path: Ścieżka do pliku
            category: Kategoria docelowa
        """
        try:
            dest_folder = self.create_category_folder(category)
            dest_path = self.handle_duplicate(file_path, dest_folder)

            relative_dest = dest_path.relative_to(self.downloads_path)

            if self.dry_run:
                print(f"✓ {file_path.name} -> {relative_dest}")
            else:
                shutil.move(str(file_path), str(dest_path))
                print(f"✓ {file_path.name} -> {relative_dest}")

            self.moved_files[category] += 1

        except Exception as e:
            error_msg = f"Błąd przenoszenia {file_path.name}: {e}"
            self.errors.append(error_msg)
            print(f"❌ {error_msg}")

    def organize(self, skip_recent_files=True, recent_days=1):
        """
        Organizuje pliki w folderze pobrane.

        Args:
            skip_recent_files: Czy pomijać świeże pliki
            recent_days: Ile dni to "świeże pliki"
        """
        if not self.downloads_path.exists():
            print(f"❌ Folder {self.downloads_path} nie istnieje!")
            return

        print(f"📁 Organizowanie folderu: {self.downloads_path}")

        if self.dry_run:
            print("🧪 TRYB TESTOWY - nie będą wykonywane żadne zmiany")

        # Oblicz granicę dla świeżych plików
        cutoff_time = datetime.now() - timedelta(days=recent_days)

        # Zbierz wszystkie pliki (pomijając foldery)
        files = [f for f in self.downloads_path.iterdir() if f.is_file()]

        for file_path in files:
            try:
                # Sprawdź czy plik jest świeży
                if skip_recent_files:
                    file_time = datetime.fromtimestamp(file_path.stat().st_mtime)
                    if file_time > cutoff_time:
                        print(f"⏭️ Pominięto (świeży plik): {file_path.name}")
                        self.skipped_files.append(file_path.name)
                        continue

                # Określ kategorię i przenieś plik
                category = self.get_file_category(file_path)
                self.move_file(file_path, category)

            except Exception as e:
                error_msg = f"Błąd przetwarzania {file_path.name}: {e}"
                self.errors.append(error_msg)
                print(f"❌ {error_msg}")

    def print_summary(self):
        """Wyświetla podsumowanie operacji."""
        print("\n📊 PODSUMOWANIE")

        total_moved = sum(self.moved_files.values())

        if total_moved > 0:
            print(f"✅ Przeniesiono {total_moved} plików:")
            for category, count in sorted(self.moved_files.items()):
                print(f"   • {category}: {count} plików")
        else:
            print("📭 Nie przeniesiono żadnych plików")

        if self.skipped_files:
            print(f"⏭️ Pominięto {len(self.skipped_files)} świeżych plików")

        if self.errors:
            print(f"❌ Wystąpiło {len(self.errors)} błędów:")
            for error in self.errors:
                print(f"   • {error}")


def main():
    """Główna funkcja programu."""
    parser = argparse.ArgumentParser(
        description="Automatyczna organizacja folderu pobrane",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Przykłady użycia:
  %(prog)s                          # Organizuj domyślny folder pobrane
  %(prog)s /path/to/downloads       # Organizuj konkretny folder
  %(prog)s --dry-run                # Tryb testowy
  %(prog)s --include-recent         # Uwzględnij świeże pliki
  %(prog)s --recent-days 3          # Ustaw próg świeżości na 3 dni
        """
    )

    parser.add_argument(
        'path',
        nargs='?',
        help='Ścieżka do folderu do organizacji (domyślnie auto-wykrycie)'
    )

    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Tryb testowy - pokaż co zostanie zrobione bez faktycznych zmian'
    )

    parser.add_argument(
        '--include-recent',
        action='store_true',
        help='Uwzględnij świeże pliki (domyślnie pomijane)'
    )

    parser.add_argument(
        '--recent-days',
        type=int,
        default=1,
        help='Ile dni to "świeże pliki" (domyślnie 1)'
    )

    args = parser.parse_args()

    # Utwórz organizator
    organizer = DownloadsOrganizer(
        downloads_path=args.path,
        dry_run=args.dry_run
    )

    # Uruchom organizację
    organizer.organize(
        skip_recent_files=not args.include_recent,
        recent_days=args.recent_days
    )

    # Pokaż podsumowanie
    organizer.print_summary()


if __name__ == '__main__':
    main()