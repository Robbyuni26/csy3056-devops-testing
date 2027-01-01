import pytest

from src.component import check_dish


@pytest.fixture
def verified_dish():
    return {
        "id": "TEST-1",
        "name": "Sample stew",
        "contains": ["tomato"],
        "may_contain": [],
        "information_complete": True,
        "verified": True,
    }


def test_verified_dish_without_selected_allergen_is_allowed(verified_dish):
    result = check_dish(verified_dish, ["peanut"])

    assert result.allowed is True
    assert result.reason == "no_selected_allergen_match"


def test_contains_match_is_blocked_case_insensitively(verified_dish):
    verified_dish["contains"] = ["Groundnut"]

    result = check_dish(verified_dish, [" groundnut "])

    assert result.allowed is False
    assert result.reason == "allergen_match"
    assert result.matched_allergens == ("groundnut",)


def test_may_contain_match_is_blocked(verified_dish):
    verified_dish["may_contain"] = ["peanuts"]

    result = check_dish(verified_dish, ["peanuts"])

    assert result.allowed is False
    assert result.reason == "allergen_match"


@pytest.mark.parametrize(
    "changes",
    [
        {"information_complete": False},
        {"verified": False},
        {"information_complete": None},
    ],
)
def test_incomplete_or_unverified_data_is_blocked(verified_dish, changes):
    verified_dish.update(changes)

    result = check_dish(verified_dish, ["peanut"])

    assert result.allowed is False
    assert result.reason == "information_unknown"


def test_missing_may_contain_field_is_blocked_as_unknown(verified_dish):
    del verified_dish["may_contain"]

    result = check_dish(verified_dish, ["peanut"])

    assert result.allowed is False
    assert result.reason == "information_unknown"


def test_empty_customer_selection_allows_complete_verified_dish(verified_dish):
    result = check_dish(verified_dish, [])

    assert result.allowed is True


@pytest.mark.parametrize(
    "dish, selected",
    [
        (None, ["peanut"]),
        ({"id": "X"}, "peanut"),
        ({"id": "X"}, [""]),
        ({"id": "X"}, [1]),
        ({"id": "X", "contains": ["peanut", 3]}, ["peanut"]),
    ],
)
def test_invalid_inputs_raise_clear_error(dish, selected):
    with pytest.raises(ValueError):
        check_dish(dish, selected)


@pytest.mark.parametrize("customer_word", ["peanuts", "groundnut", "groundnuts"])
def test_other_names_for_peanut_are_blocked(verified_dish, customer_word):
    """Groundnut is another name for peanut, so every name must block the dish."""
    verified_dish["contains"] = ["peanut"]

    result = check_dish(verified_dish, [customer_word])

    assert result.allowed is False
    assert result.reason == "allergen_match"
    assert result.matched_allergens == (customer_word,)


def test_unrecognised_customer_word_is_blocked(verified_dish):
    """A typo must not be treated as 'no allergen found'."""
    result = check_dish(verified_dish, ["penut"])

    assert result.allowed is False
    assert result.reason == "unrecognised_allergen"


def test_unrecognised_word_in_dish_record_is_blocked(verified_dish):
    verified_dish["contains"] = ["penut"]

    result = check_dish(verified_dish, ["peanut"])

    assert result.allowed is False
    assert result.reason == "information_unknown"
