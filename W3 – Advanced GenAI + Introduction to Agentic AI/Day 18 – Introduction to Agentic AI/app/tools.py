
import ast
import operator
import json
import requests

from langchain_core.tools import tool


# -----------------------------
# SAFE CALCULATOR
# -----------------------------

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def evaluate_expression(node):
    """
    Evaluate only approved mathematical operations.
    """

    if isinstance(node, ast.Constant):
        if (
            isinstance(node.value, bool)
            or not isinstance(node.value, (int, float))
        ):
            raise ValueError("Only numbers are allowed")

        return node.value

    if isinstance(node, ast.BinOp):
        operator_type = type(node.op)

        if operator_type not in OPERATORS:
            raise ValueError("Unsupported operator")

        left = evaluate_expression(node.left)
        right = evaluate_expression(node.right)

        # Prevent excessively large exponentiation.
        if operator_type == ast.Pow and abs(right) > 10:
            raise ValueError("Exponent is too large")

        result = OPERATORS[operator_type](left, right)

        if isinstance(result, (int, float)):
            if abs(result) > 1e100:
                raise ValueError("Result is too large")

        return result

    if isinstance(node, ast.UnaryOp):
        operator_type = type(node.op)

        if operator_type not in OPERATORS:
            raise ValueError("Unsupported unary operator")

        value = evaluate_expression(node.operand)

        return OPERATORS[operator_type](value)

    raise ValueError("Invalid mathematical expression")


@tool
def calculator(expression: str) -> str:
    """
    Calculate mathematical expressions.

    Use this tool for addition, subtraction,
    multiplication, division, powers and modulo.

    Example: 250 * 40
    """

    try:
        if len(expression) > 100:
            raise ValueError("Expression is too long")

        tree = ast.parse(expression, mode="eval")

        result = evaluate_expression(tree.body)

        return json.dumps({
            "expression": expression,
            "result": result
        })

    except ZeroDivisionError:
        return json.dumps({
            "error": "Division by zero is not allowed"
        })

    except Exception as error:
        return json.dumps({
            "error": str(error)
        })


# -----------------------------
# WEATHER TOOL
# -----------------------------

@tool
def get_weather(city: str) -> str:
    """
    Get current weather information for a city.

    Use this tool when the user asks about
    current temperature, humidity, wind or weather
    conditions in a location.

    Input: city name, such as Mumbai or London.
    """

    try:
        # 1. Find city coordinates.
        geo_url = (
            "https://geocoding-api.open-meteo.com/v1/search"
        )

        geo_response = requests.get(
            geo_url,
            params={
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            },
            timeout=10
        )

        geo_response.raise_for_status()

        geo_data = geo_response.json()

        results = geo_data.get("results", [])

        if not results:
            return json.dumps({
                "error": f"City not found: {city}"
            })

        location = results[0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        # 2. Fetch current weather.
        weather_url = (
            "https://api.open-meteo.com/v1/forecast"
        )

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "precipitation,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "timezone": "auto"
            },
            timeout=10
        )

        weather_response.raise_for_status()

        weather_data = weather_response.json()

        current = weather_data.get("current", {})

        return json.dumps({
            "city": location["name"],
            "country": location.get("country"),
            "temperature_c": current.get("temperature_2m"),
            "feels_like_c": current.get("apparent_temperature"),
            "humidity_percent": current.get(
                "relative_humidity_2m"
            ),
            "wind_speed_kmh": current.get("wind_speed_10m"),
            "precipitation_mm": current.get("precipitation"),
            "weather_code": current.get("weather_code"),
            "observed_at": current.get("time"),
            "timezone": weather_data.get("timezone")
        })

    except requests.RequestException:
        return json.dumps({
            "error": "Weather service is temporarily unavailable"
        })

    except Exception:
        return json.dumps({
            "error": "Unable to retrieve weather information"
        })
