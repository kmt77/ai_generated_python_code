# Generated with Visual studio copilot ai tool
import ast
import operator

_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

def calculate(expression):
    """Evaluate a basic arithmetic expression without executing arbitrary code."""
    tree = ast.parse(expression, mode="eval")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
            return _BINARY_OPERATORS[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
            return _UNARY_OPERATORS[type(node.op)](evaluate(node.operand))
        raise ValueError("Unsupported expression")

    return evaluate(tree)

def main():
    print("Calculator (+, -, *, /, //, %, **, parentheses). Type 'q' to quit.")
    while True:
        expression = input("> ").strip()
        if expression.lower() in {"q", "quit", "exit"}:
            break
        if not expression:
            continue
        try:
            print(calculate(expression))
        except (SyntaxError, ValueError, TypeError, ZeroDivisionError, OverflowError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
