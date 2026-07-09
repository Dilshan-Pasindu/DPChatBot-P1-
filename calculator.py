"""Simple calculator utilities for DP Bot."""

from __future__ import annotations

import ast
import operator
from typing import Callable, Dict


class Calculator:
    """Safely evaluate simple arithmetic expressions."""

    _OPERATORS: Dict[str, Callable[[float, float], float]] = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
    }

    def evaluate(self, expression: str) -> str:
        """Evaluate a basic arithmetic expression."""
        try:
            expr = expression.replace("calculate", "", 1).strip()
            if not expr:
                return "Please provide an expression."
            parsed = ast.parse(expr, mode="eval")
            return self._evaluate_node(parsed.body)
        except (SyntaxError, ValueError, ZeroDivisionError, TypeError):
            return "Invalid calculation. Use a format such as calculate 5+5"

    def _evaluate_node(self, node: ast.AST) -> str:
        """Recursively evaluate a parsed expression tree."""
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return str(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in self._OPERATORS:
            left = self._evaluate_node(node.left)
            right = self._evaluate_node(node.right)
            result = self._OPERATORS[type(node.op)](float(left), float(right))
            return str(result)
        raise ValueError("Unsupported expression")
