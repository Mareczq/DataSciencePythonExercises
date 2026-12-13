"""Raport z danych churn (data/churn.csv) - wersja rozszerzona i zrefaktoryzowana."""
import pandas as pd

DATA_PATH = '../../../../data/churn.csv'  # z folderu submissions/<login>/lab02/ai_workshop


def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def basic_report(df: pd.DataFrame, target: str = 'churned') -> dict:
    return {
        'rows': len(df),
        'columns': len(df.columns),
        'missing_values': int(df.isna().sum().sum()),
        'target_distribution': df[target].value_counts().to_dict() if target in df.columns else {},
    }


def missing_by_column(df: pd.DataFrame) -> dict:
    """Braki danych w podziale na kolumny (tylko kolumny, w których występują)."""
    missing = df.isna().sum()
    return {col: int(n) for col, n in missing.items() if n > 0}


def most_missing_column(df: pd.DataFrame):
    """Kolumna z największą liczbą braków danych: (nazwa, liczba) albo None, gdy braków nie ma."""
    missing = missing_by_column(df)
    if not missing:
        return None
    name = max(missing, key=missing.get)
    return name, missing[name]


def churn_rate_by(df: pd.DataFrame, column: str, target: str = 'churned') -> dict:
    """Odsetek churnu (0-1) w grupach wyznaczonych przez `column`."""
    if column not in df.columns or target not in df.columns:
        return {}
    return df.groupby(column)[target].mean().round(3).to_dict()


def numeric_summary(df: pd.DataFrame) -> dict:
    """Średnia, mediana i odchylenie standardowe kolumn liczbowych (bez id i celu)."""
    numeric = df.select_dtypes('number').drop(columns=['customer_id', 'churned'], errors='ignore')
    return numeric.agg(['mean', 'median', 'std']).round(2).to_dict()


def extended_report(df: pd.DataFrame, target: str = 'churned') -> dict:
    report = basic_report(df, target)
    report['missing_by_column'] = missing_by_column(df)
    report['most_missing_column'] = most_missing_column(df)
    if target in df.columns:
        report['churn_rate'] = round(float(df[target].mean()), 3)
        report['churn_rate_by_contract'] = churn_rate_by(df, 'contract', target)
        report['churn_rate_by_internet'] = churn_rate_by(df, 'internet', target)
    report['numeric_summary'] = numeric_summary(df)
    return report


if __name__ == '__main__':
    # Dane lokalne z repo kursu (nie wymagają internetu). Uruchom z folderu ai_workshop:
    #   python analyze_heart_data.py
    data = load_data(DATA_PATH)
    for name, value in extended_report(data).items():
        print(f'{name}: {value}')
