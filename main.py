from __future__ import annotations
from fastmcp import FastMCP

mcp = FastMCP("arith")


def _as_number(x):
    """Accept ints/floats or numeric strings."""

    if isinstance(x, (int, float)):
        return float(x)

    if isinstance(x, str):
        return float(x.strip())

    raise TypeError(
        "Expected a number (int/float or numeric string)"
    )


@mcp.tool()
async def add(a: float, b: float) -> float:
    """Return a + b."""
    return _as_number(a) + _as_number(b)


@mcp.tool()
async def subtract(a: float, b: float) -> float:
    """Return a - b."""
    return _as_number(a) - _as_number(b)


@mcp.tool()
async def multiply(a: float, b: float) -> float:
    """Return a * b."""
    return _as_number(a) * _as_number(b)


@mcp.tool()
async def divide(a: float, b: float) -> float:
    """Return a / b."""

    b = _as_number(b)

    if b == 0:
        raise ValueError("Division by zero is not allowed")

    return _as_number(a) / b


@mcp.tool()
async def power(a: float, b: float) -> float:
    """Return a raised to the power b."""
    return _as_number(a) ** _as_number(b)


@mcp.tool()
async def modulus(a: float, b: float) -> float:
    """Return a % b."""

    b = _as_number(b)

    if b == 0:
        raise ValueError("Modulo by zero is not allowed")

    return _as_number(a) % b


@mcp.tool()
async def floor_divide(a: float, b: float) -> float:
    """Return a // b."""

    b = _as_number(b)

    if b == 0:
        raise ValueError("Division by zero is not allowed")

    return _as_number(a) // b


@mcp.tool()
async def average(numbers: list[float]) -> float:
    """Return average of a list of numbers."""

    if not numbers:
        raise ValueError("List cannot be empty")

    nums = [_as_number(n) for n in numbers]

    return sum(nums) / len(nums)


@mcp.tool()
async def maximum(numbers: list[float]) -> float:
    """Return maximum value from list."""

    if not numbers:
        raise ValueError("List cannot be empty")

    return max(_as_number(n) for n in numbers)


@mcp.tool()
async def minimum(numbers: list[float]) -> float:
    """Return minimum value from list."""

    if not numbers:
        raise ValueError("List cannot be empty")

    return min(_as_number(n) for n in numbers)


if __name__ == "__main__":
    mcp.run()