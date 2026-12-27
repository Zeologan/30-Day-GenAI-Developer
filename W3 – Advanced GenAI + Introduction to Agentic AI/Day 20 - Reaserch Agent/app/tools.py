import requests
import ast
import operator
from langchain_core.tools import tool
from langgraph.types import interrupt
from app.config import TAVILY_API_KEY


@tool
def search_web(query: str) -> str:
    """
    Search the internet for current information.
    Use this tool when the user asks for research,
    recent facts, prices or external information.
    """

    if not TAVILY_API_KEY:
        return "Error: TAVILY_API_KEY is missing."

    try:

        url = "https://api.tavily.com/search"

        payload = {
            "api_key": TAVILY_API_KEY,
            "query": query,
            "search_depth": "basic",
            "max_results": 5
        }

        response = requests.post(
            url,
            json=payload,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        results = data.get("results", [])

        if not results:
            return "No search results found."

        formatted_results = []

        for item in results:

            formatted_results.append(
                f"""
                Title: {item.get('title')}
                URL: {item.get('url')}
                Content: {item.get('content')}
                """
            )

        return "\n".join(formatted_results)

    except requests.RequestException as error:

        return f"Search service error: {error}"

    except Exception as error:

        return f"Unexpected search error: {error}"



# Calculator 
ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod
}

def safe_calculate(expression):

    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):

            if type(node.value) not in (int, float):
                raise ValueError("Only numbers are allowed")

            return node.value

        if isinstance(node, ast.BinOp):

            operator_type = type(node.op)

            if operator_type not in ALLOWED_OPERATORS:
                raise ValueError("Operator not allowed")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if operator_type is ast.Pow and abs(right) > 10:
                raise ValueError("Exponent is too large")

            result = ALLOWED_OPERATORS[operator_type](
                left,
                right
            )

            if abs(result) > 1e100:
                raise ValueError("Result is too large")

            return result

        if isinstance(node, ast.UnaryOp):

            value = evaluate(node.operand)

            if isinstance(node.op, ast.USub):
                return -value

            if isinstance(node.op, ast.UAdd):
                return value

            raise ValueError("Unary operator not allowed")

        raise ValueError("Invalid mathematical expression")

    parsed_expression = ast.parse(
        expression,
        mode="eval"
    )

    return evaluate(parsed_expression)


@tool
def calculator(expression: str) -> str:
    """
    Calculate mathematical expressions.
    Use this tool for arithmetic, percentages,
    multiplication, division and other calculations.
    """

    try:

        result = safe_calculate(expression)

        return f"Calculation result: {result}"

    except Exception as error:

        return f"Calculation error: {error}"



# Simulate Submitting a Purchase Request.

@tool
def submit_purchase_request(
    product: str,
    amount: float,
    reason: str
) -> str:
    """
    Submit a purchase request.
    Always requires human approval before proceeding.
    Never execute without approval.
    """

    if amount <= 0 or amount > 100000:
        return "Rejected: Amount must be between 0 and 100000."

    approval = interrupt({
        "action": "submit_purchase_request",
        "product": product,
        "amount": amount,
        "reason": reason,
        "message": "Do you approve this purchase request?"
    })

    if not isinstance(approval, dict):
        return "Request cancelled: Invalid approval response."

    if approval.get("approved") is not True:
        return "Purchase request cancelled by human reviewer."

    # Demo only: no real purchase is made.
    return (
        f"Demo request approved for {product}. "
        f"Amount: {amount}. Reason: {reason}. "
        "No actual purchase was made."
    )