from pathlib import Path

import pytest

from src.component import check_dish, load_menu


@pytest.mark.integration
def test_sample_menu_records_flow_through_allergen_checker():
    menu_path = Path(__file__).parents[1] / "data" / "sample_menu.json"
    menu = load_menu(menu_path)
    decisions = {dish["id"]: check_dish(dish, ["peanut"]) for dish in menu}

    assert decisions["GH-001"].allowed is True
    assert decisions["GH-002"].reason == "allergen_match"
    assert decisions["GH-003"].reason == "information_unknown"
