
from typing import Union

Number = Union[int, float]

BULKY_VOLUME_THRESHOLD_CM3 = 1_000_000  # cm^3
BULKY_DIMENSION_THRESHOLD_CM = 150      # cm
HEAVY_MASS_THRESHOLD_KG = 20            # kg


def _validate_nonnegative_number(name: str, value: Number) -> None:
    """Validate that value is an int/float (not bool) and >= 0."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number (int or float), got {type(value).__name__}.")
    if value < 0:
        raise ValueError(f"{name} must be non-negative, got {value}.")


def sort(width: Number, height: Number, length: Number, mass: Number) -> str:
    """Return the stack for a package given its dimensions (cm) and mass (kg).

    Rules:
    - Bulky if volume >= 1,000,000 cm^3 OR any dimension >= 150 cm
    - Heavy if mass >= 20 kg
    - REJECTED if both heavy and bulky
    - SPECIAL if either heavy or bulky (but not both)
    - STANDARD otherwise

    Parameters
    ----------
    width, height, length : int | float
        Dimensions in centimeters. Must be non-negative.
    mass : int | float
        Mass in kilograms. Must be non-negative.

    Returns
    -------
    str
        One of: "STANDARD", "SPECIAL", "REJECTED".
    """
    _validate_nonnegative_number("width", width)
    _validate_nonnegative_number("height", height)
    _validate_nonnegative_number("length", length)
    _validate_nonnegative_number("mass", mass)

    volume = width * height * length
    bulky = (
        volume >= BULKY_VOLUME_THRESHOLD_CM3
        or width  >= BULKY_DIMENSION_THRESHOLD_CM
        or height >= BULKY_DIMENSION_THRESHOLD_CM
        or length >= BULKY_DIMENSION_THRESHOLD_CM
    )
    heavy = mass >= HEAVY_MASS_THRESHOLD_KG

    # Use at least one ternary operator as requested.
    return "REJECTED" if (bulky and heavy) else ("SPECIAL" if (bulky or heavy) else "STANDARD")


if __name__ == "__main__":
    # Simple demo CLI
    import argparse
    p = argparse.ArgumentParser(description="Dispatch package to stack based on size/mass.")
    p.add_argument("--width",  type=float, required=True)
    p.add_argument("--height", type=float, required=True)
    p.add_argument("--length", type=float, required=True)
    p.add_argument("--mass",   type=float, required=True)
    args = p.parse_args()

    result = sort(args.width, args.height, args.length, args.mass)
    print(result)
