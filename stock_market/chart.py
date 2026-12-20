"""Small terminal-friendly price chart renderer."""

from collections.abc import Sequence


def render_chart(
    history: Sequence[float], *, width: int = 48, height: int = 10
) -> str:
    """Render a history as a dependency-free ASCII line chart."""
    if not history:
        raise ValueError("Cannot chart an empty price history.")
    if width < 2 or height < 2:
        raise ValueError("Chart width and height must both be at least two.")

    values = list(history[-width:])
    low, high = min(values), max(values)
    points = [
        round((value - low) / (high - low) * (height - 1))
        if high != low
        else (height - 1) // 2
        for value in values
    ]
    rows = [[" " for _ in values] for _ in range(height)]
    for column, point in enumerate(points):
        rows[height - 1 - point][column] = "*"

    chart = [
        f"{high:8.2f} |{''.join(rows[0])}",
        *(f"         |{''.join(row)}" for row in rows[1:-1]),
        f"{low:8.2f} |{''.join(rows[-1])}",
        "         +" + "-" * len(values),
        "          oldest" + " " * max(0, len(values) - 16) + "latest",
    ]
    return "\n".join(chart)
