"""Small, fail-closed allergen decision component for a coursework prototype.

The sample data is fictional. An ``allowed`` result means only that the supplied
record contains no selected allergen and is marked complete and verified; it is
not a guarantee about food prepared in a real kitchen.
"""

from __future__ import annotations

import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping


@dataclass(frozen=True)
class Decision:
    """The outcome and explanation returned for one dish."""

    dish_id: str
    allowed: bool
    reason: str
    matched_allergens: tuple[str, ...] = ()


def _normalise_allergens(values: Any, field_name: str) -> set[str]:
    """Validate and normalise an allergen collection for case-insensitive checks."""
    if isinstance(values, str) or not isinstance(values, (list, tuple, set, frozenset)):
        raise ValueError(f"{field_name} must be a list of allergen names")

    normalised: set[str] = set()
    for value in values:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field_name} must contain non-empty strings")
        normalised.add(value.strip().casefold())
    return normalised


def check_dish(dish: Mapping[str, Any], customer_allergens: Iterable[str]) -> Decision:
    """Decide whether a dish may be recommended under the prototype rules.

    Known ``contains`` and ``may_contain`` matches are blocked. Missing,
    incomplete, or unverified information is also blocked. Only complete,
    verified information with no matching allergen is allowed.

    Invalid data types raise ``ValueError`` so malformed records are visible
    during validation instead of being silently interpreted as safe.
    """
    if not isinstance(dish, Mapping):
        raise ValueError("dish must be a mapping")
    dish_id = dish.get("id")
    if not isinstance(dish_id, str) or not dish_id.strip():
        raise ValueError("dish must have a non-empty string id")

    if isinstance(customer_allergens, str):
        raise ValueError("customer_allergens must be a collection, not a string")
    try:
        selected = _normalise_allergens(list(customer_allergens), "customer_allergens")
    except TypeError as exc:
        raise ValueError("customer_allergens must be an iterable of strings") from exc

    information_fields_present = "contains" in dish and "may_contain" in dish
    contains = _normalise_allergens(dish["contains"], "contains") if "contains" in dish else set()
    may_contain = (
        _normalise_allergens(dish["may_contain"], "may_contain")
        if "may_contain" in dish
        else set()
    )
    matches = selected.intersection(contains | may_contain)
    if matches:
        return Decision(
            dish_id=dish_id,
            allowed=False,
            reason="allergen_match",
            matched_allergens=tuple(sorted(matches)),
        )

    if (
        not information_fields_present
        or dish.get("information_complete") is not True
        or dish.get("verified") is not True
    ):
        return Decision(dish_id=dish_id, allowed=False, reason="information_unknown")

    return Decision(dish_id=dish_id, allowed=True, reason="no_selected_allergen_match")


def load_menu(path: Path) -> list[dict[str, Any]]:
    """Load the fictional JSON menu used by the command-line demonstration."""
    with path.open(encoding="utf-8") as menu_file:
        data = json.load(menu_file)
    if not isinstance(data, list):
        raise ValueError("menu file must contain a JSON list")
    return data


def main(argv: list[str] | None = None) -> int:
    """Print decisions for the sample menu; allergens are command-line arguments."""
    selected = argv if argv is not None else sys.argv[1:]
    if not selected:
        print("Usage: python -m src.component <allergen> [<allergen> ...]")
        return 2

    menu_path = Path(__file__).resolve().parents[1] / "data" / "sample_menu.json"
    try:
        menu = load_menu(menu_path)
        decisions = [asdict(check_dish(dish, selected)) for dish in menu]
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1

    print(json.dumps(decisions, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
