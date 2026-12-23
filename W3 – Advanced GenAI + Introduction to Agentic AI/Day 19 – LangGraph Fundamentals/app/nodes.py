
import ast
import operator
import re

from app.config import llm

# ---------------------------------
# 1. ROUTER NODE
# ---------------------------------

def router_node(state):

    question = state["question"]

    prompt = f"""
    Classify the user's question into exactly one category.

    MATH:
    The user is asking for a mathematical calculation.

    GENERAL:
    The user is asking for an explanation,
    definition or general information.

    Return only one word:
    MATH or GENERAL.

    User question: {question}
    """

    response = llm.invoke(prompt)

    decision = response.content.strip().upper()

    if decision not in ["MATH", "GENERAL"]:
        decision = "GENERAL"

    print(f"Router selected: {decision}")

    return {
        "route": decision
    }

# ---------------------------------
# 2. SAFE CALCULATOR
# ---------------------------------

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod
}

def calculate_expression(node):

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
            raise ValueError("Unsupported operation")

        left = calculate_expression(node.left)
        right = calculate_expression(node.right)

        result = OPERATORS[operator_type](left, right)

        if abs(result) > 1e100:
            raise ValueError("Result is too large")

        return result

    if isinstance(node, ast.UnaryOp):

        value = calculate_expression(node.operand)

        if isinstance(node.op, ast.USub):
            return -value

        if isinstance(node.op, ast.UAdd):
            return value

        raise ValueError("Unsupported unary operation")

    raise ValueError("Invalid mathematical expression")

# ---------------------------------
# 3. CALCULATOR NODE
# ---------------------------------

def calculator_node(state):

    question = state["question"]

    pattern = (
        r"[-+]?\d+(?:\.\d+)?"
        r"(?:\s*[\+\-\*/%]\s*[-+]?\d+(?:\.\d+)?)+"
    )

    match = re.search(pattern, question)

    if not match:
        return {
            "answer": (
                "I could not identify a valid "
                "mathematical expression."
            )
        }

    expression = match.group()

    try:

        tree = ast.parse(expression, mode="eval")

        result = calculate_expression(tree.body)

        answer = (
            f"Expression: {expression}\n"
            f"Result: {result}"
        )

    except ZeroDivisionError:

        answer = "Error: Division by zero."

    except Exception:

        answer = "Unable to calculate this expression."

    print("Calculator node executed")

    return {
        "answer": answer
    }

# ---------------------------------
# 4. GENERAL RESPONSE NODE
# ---------------------------------

def general_node(state):

    question = state["question"]

    prompt = f"""
    You are a helpful AI assistant.

    Answer the user's question clearly
    and in simple language.

    User question:
    {question}
    """

    response = llm.invoke(prompt)

    print("General response node executed")

    return {
        "answer": response.content
    }