"""Lab 02 – Python dla Data Science i weryfikacja kodu od AI."""
import re

# --- część A ---
def moving_average(xs, k):
    """Średnia krocząca z oknem k. Zwraca listę długości len(xs)-k+1.

    Gdy k > len(xs) lub k < 1 -> ValueError.
    moving_average([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]
    """
    xs = list(xs)  # kopia: nie zmieniamy wejścia i obsługujemy dowolny iterowalny
    if k < 1 or k > len(xs):
        raise ValueError(f"k musi spełniać 1 <= k <= len(xs); k={k}, len(xs)={len(xs)}")
    # sum() liczone od nowa dla każdego okna: O(n*k), ale bez kumulacji błędu
    # zmiennoprzecinkowego, który dawałaby aktualizowana na bieżąco suma okna
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def flatten(nested):
    """Spłaszcz dowolnie zagnieżdżone listy/krotki do płaskiej listy.

    Łańcuchy znaków traktuj jako wartości atomowe.
    flatten([1, [2, (3, "ab")], []]) == [1, 2, 3, "ab"]
    """
    out = []
    stack = [iter(nested)]  # iteracyjnie, więc brak limitu rekurencji
    while stack:
        for item in stack[-1]:
            if isinstance(item, (list, tuple)):
                stack.append(iter(item))
                break
            out.append(item)
        else:
            stack.pop()
    return out


# --- część B ---
_LOG_RE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<level>[A-Za-z]+) \[(?P<module>[^\[\]]+)\] (?P<message>.+)$"
)


def parse_log_line(line):
    """Sparsuj linię logu 'YYYY-MM-DD HH:MM:SS LEVEL [modul] wiadomość'.

    Zwróć dict z kluczami: date, time, level, module, message.
    Gdy format niepoprawny -> zwróć None.
    """
    if not isinstance(line, str):
        return None
    match = _LOG_RE.match(line.strip())
    return match.groupdict() if match else None


def group_by_key(rows, key):
    """Zgrupuj listę słowników po wartości klucza `key`.

    Zwróć dict {wartość: [wiersze...]} z zachowaniem kolejności wejścia.
    Wiersze bez klucza pomiń.
    """
    groups = {}
    for row in rows:
        if key in row:
            groups.setdefault(row[key], []).append(row)
    return groups
