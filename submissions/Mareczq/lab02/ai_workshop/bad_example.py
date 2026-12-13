def average_age(records):
    """Średni wiek z listy słowników {'name': ..., 'age': ...}.

    Pusta lista -> ValueError (zamiast niejasnego ZeroDivisionError).
    """
    if not records:
        raise ValueError('records nie może być puste')
    total = 0
    for record in records:
        total += record['age']
    # BŁĄD z oryginału: było len(record) (długość OSTATNIEGO słownika = liczba
    # jego kluczy), a ma być len(records) (liczba rekordów).
    return total / len(records)


if __name__ == '__main__':
    sample = [
        {'name': 'Anna', 'age': 21},
        {'name': 'Piotr', 'age': 23},
        {'name': 'Maria', 'age': 25},
    ]
    print(average_age(sample))  # 23.0
