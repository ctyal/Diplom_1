import pytest
from unittest.mock import Mock
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:
    def test_empty_burger_is_empty(self, burger):
        assert burger.bun is None
        assert burger.ingredients == []
    
    def test_set_buns_success(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_set_buns_replace_success(self, burger, mock_bun):
        new_bun = Mock()
        burger.set_buns(mock_bun)
        burger.set_buns(new_bun)
        assert burger.bun == new_bun

    def test_add_ingredient_success(self, burger_with_bun, mock_ingredient):
        ing1 = mock_ingredient("ING1", 1, INGREDIENT_TYPE_FILLING)
        burger_with_bun.add_ingredient(ing1)
        assert burger_with_bun.ingredients == [ing1]

    def test_add_several_ingredients_success(self, burger_with_bun, mock_ingredient):
        ingredients = [
            mock_ingredient("ING1", 1, INGREDIENT_TYPE_SAUCE),
            mock_ingredient("ING2", 2, INGREDIENT_TYPE_FILLING)
        ]
        for item in ingredients:
            burger_with_bun.add_ingredient(item)
        assert burger_with_bun.ingredients == ingredients

    def test_remove_ingredient(self, burger_with_bun, mock_ingredient):
        ingredients = [
            mock_ingredient("ING1", 1, INGREDIENT_TYPE_SAUCE),
            mock_ingredient("ING2", 2, INGREDIENT_TYPE_FILLING)
        ]
        for item in ingredients:
            burger_with_bun.add_ingredient(item)
        burger_with_bun.remove_ingredient(1)       
        assert burger_with_bun.ingredients == [ingredients[0]]

    def test_remove_invalid_ingredient_raises_error(self, burger_with_bun):
        with pytest.raises(IndexError):
            burger_with_bun.remove_ingredient(0)

    @pytest.mark.parametrize(
        "old_index, new_index, expected_order",
        [
            (2, 0, [2, 0, 1]),
            (0, 2, [1, 2, 0]),
        ],
    )
    def test_move_ingredient_success(self, burger_with_bun, mock_ingredient, old_index, new_index, expected_order):
        ingredients = [
            mock_ingredient("ING1", 1, INGREDIENT_TYPE_SAUCE),
            mock_ingredient("ING2", 2, INGREDIENT_TYPE_FILLING),
            mock_ingredient("ING3", 3, INGREDIENT_TYPE_FILLING)
        ]
        for item in ingredients:
            burger_with_bun.add_ingredient(item)

        burger_with_bun.move_ingredient(old_index, new_index)
        assert burger_with_bun.ingredients == [ingredients[i] for i in expected_order]

    def test_move_invalid_ingredient_raises_error(self, burger_with_bun):
        with pytest.raises(IndexError):
            burger_with_bun.move_ingredient(0, 1)

    @pytest.mark.parametrize(
        "ingredient_prices, expected_price",
        [
            ([], 20),         # только булка (10 * 2)
            ([1], 21),        # булка + 1 ингредиент (10 * 2 + 1)
            ([1, 2], 23),     # булка + 2 ингредиента (10 * 2 + 1 + 2)
        ],
    )
    def test_get_price_success(self, burger_with_bun, mock_ingredient, ingredient_prices, expected_price):
        for price in ingredient_prices:
            burger_with_bun.add_ingredient(mock_ingredient("ING", price, INGREDIENT_TYPE_FILLING))
        assert burger_with_bun.get_price() == expected_price

    def test_get_price_without_bun_raises_error(self, burger):
        with pytest.raises(AttributeError):
            burger.get_price()

    def test_get_receipt_only_bun_success(self, burger_with_bun):
        expected_receipt = (
            "(==== Mock Bun ====)\n"
            "(==== Mock Bun ====)\n"
            "\n"
            "Price: 20"
        )
        assert burger_with_bun.get_receipt() == expected_receipt

    def test_get_receipt_with_ingredients_success(self, burger_with_bun, mock_ingredient):
        ingredients = [
            mock_ingredient("Вкусный соус", 1, INGREDIENT_TYPE_SAUCE),
            mock_ingredient("Колбасюня", 2, INGREDIENT_TYPE_FILLING)
        ]
        for item in ingredients:
            burger_with_bun.add_ingredient(item)
        expected_receipt = (
            "(==== Mock Bun ====)\n"
            "= sauce Вкусный соус =\n"
            "= filling Колбасюня =\n"
            "(==== Mock Bun ====)\n"
            "\n"
            "Price: 23"
        )
        assert burger_with_bun.get_receipt() == expected_receipt 
