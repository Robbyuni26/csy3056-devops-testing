import pytest

from src.component import check_dish


@pytest.mark.regression
def test_regression_may_contain_allergen_must_never_be_allowed():
    """Protect against a regression that checks only the contains list."""
    dish = {
        "id": "REG-1",
        "name": "Synthetic sample dish",
        "contains": [],
        "may_contain": ["sesame"],
        "information_complete": True,
        "verified": True,
    }

    result = check_dish(dish, ["sesame"])

    assert result.allowed is False
    assert result.reason == "allergen_match"
    assert result.matched_allergens == ("sesame",)


@pytest.mark.regression
def test_regression_groundnut_must_block_a_dish_containing_peanut():
    """Protect against exact-word matching, which allowed groundnut soup."""
    dish = {
        "id": "REG-2",
        "name": "Synthetic groundnut soup",
        "contains": ["peanut"],
        "may_contain": [],
        "information_complete": True,
        "verified": True,
    }

    result = check_dish(dish, ["groundnut"])

    assert result.allowed is False
    assert result.reason == "allergen_match"
