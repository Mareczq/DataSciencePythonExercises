import pytest
from risk_score import calculate_risk_score


def test_calculate_risk_score_returns_float():
    result = calculate_risk_score(50, 200, 150)
    assert isinstance(result, float)


def test_calculate_risk_score_expected_value():
    # 52*0.2 + 240*0.05 - 150*0.03 = 10.4 + 12 - 4.5 = 17.9
    # (oryginalny test oczekiwał 18.9 - to test był błędny, nie funkcja)
    assert calculate_risk_score(52, 240, 150) == 17.9


def test_calculate_risk_score_invalid_age():
    with pytest.raises(ValueError):
        calculate_risk_score(-1, 240, 150)


@pytest.mark.parametrize('args', [(0, 240, 150), (50, 0, 150), (50, 240, 0), (50, 240, -5)])
def test_calculate_risk_score_zero_or_negative_values(args):
    # własny przypadek brzegowy: zero też nie jest "positive"
    with pytest.raises(ValueError):
        calculate_risk_score(*args)


def test_calculate_risk_score_can_be_negative():
    # niski wiek i cholesterol, wysokie tętno -> wynik poniżej zera
    assert calculate_risk_score(1, 1, 200) == -5.75
