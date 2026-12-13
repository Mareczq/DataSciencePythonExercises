"""Lab 01 – Git, GitHub, środowisko i pierwszy kontakt z Copilot Chat."""
import re
import unicodedata

# Polskie litery, których NFKD nie rozkłada na literę bazową + znak
# diakrytyczny (ł/Ł). Pozostałe (ą, ć, ę, ń, ó, ś, ź, ż) obsługuje NFKD.
_PL_EXTRA = str.maketrans({"ł": "l", "Ł": "L"})


# --- część A ---
def slugify(title):
    """Zamień tytuł na slug: małe litery, tylko [a-z0-9], słowa łączone '-'.

    Polskie znaki zamień na odpowiedniki ASCII (ł->l, ą->a ...).
    slugify("Cześć, Świat!  2024") == "czesc-swiat-2024"
    """
    text = title.translate(_PL_EXTRA)
    # NFKD rozdziela np. "ś" na "s" + znak łączący; znaki łączące wyrzucamy.
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower()
    # każdy ciąg znaków spoza [a-z0-9] -> jeden myślnik, potem obcięcie brzegów
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


# --- część B ---
def word_freq(text, n=3):
    """Zwróć listę n najczęstszych słów jako [(słowo, liczba), ...].

    Ignoruj wielkość liter i znaki interpunkcyjne. Remisy rozstrzygaj
    alfabetycznie (rosnąco po słowie).
    """
    if n <= 0:
        return []
    cleaned = ""
    for ch in text.lower():
        if ch.isalnum():
            cleaned += ch
        else:
            cleaned += " "
    counts = {}
    for word in cleaned.split():
        counts[word] = counts.get(word, 0) + 1
    items = sorted(counts.items(), key=lambda p: (-p[1], p[0]))
    return items[:n]
