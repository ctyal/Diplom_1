import pytest
from unittest.mock import Mock
from praktikum.burger import Burger


@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = "Mock Bun"
    bun.get_price.return_value = 10
    return bun


@pytest.fixture
def mock_ingredient():
    def _make_ingredient(name, price, ing_type):
        ingredient = Mock()
        ingredient.get_name.return_value = name
        ingredient.get_price.return_value = price
        ingredient.get_type.return_value = ing_type
        return ingredient
    return _make_ingredient


@pytest.fixture
def burger_with_bun(mock_bun):
    burger = Burger()
    burger.set_buns(mock_bun)
    return burger

@pytest.fixture
def burger():
    return Burger()
