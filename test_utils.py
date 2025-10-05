import pytest
from utils import get_tallest_hero


GENDERS = ["Male", "Female", "-", None]


def test_return_type():
    hero = get_tallest_hero("Male", True)
    assert isinstance(hero, dict) or hero is None


@pytest.mark.parametrize(
    "gender,has_work",
    [(gender, has_work) for gender in GENDERS for has_work in [True, False, None]],
)
def test_tallest_hero_combinations(gender, has_work):
    hero = get_tallest_hero(gender, has_work)

    if hero is None:
        if None in (gender, has_work):
            assert True, "Неверный ввод, герой не найден"
        else:
            assert False, "Герой должен быть найден"
    else:
        assert hero["appearance"]["gender"] == gender, "Пол совпадает"

        occupation = hero["work"]["occupation"]
        if has_work:
            assert occupation != "-", "Работа есть"
        else:
            assert occupation == "-", "Работы нет"
