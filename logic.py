import math
import sympy as sp

def evaluate_expression(expression):
    """
    Evaluates standard scientific math expressions.
    """
    try:
        # Sanitize and translate UI symbols to Python math syntax
        content = expression
        content = content.replace('^', '**')
        content = content.replace('sqrt', 'math.sqrt')
        content = content.replace('sin', 'math.sin')
        content = content.replace('cos', 'math.cos')
        content = content.replace('tan', 'math.tan')
        content = content.replace('log', 'math.log10')
        content = content.replace('pi', 'math.pi')
        content = content.replace('e', 'math.e')

        # Calculate
        result = str(eval(content))
        return result
    except ZeroDivisionError:
        return "Div by Zero"
    except SyntaxError:
        return "Syntax Error"
    except Exception as e:
        return "Error"

def solve_for_x(equation_str):
    """
    Uses SymPy to solve algebraic equations for x.
    Expects expressions implicitly equal to zero (e.g., '2*x - 4')
    """
    try:
        x = sp.symbols('x')
        # specific fix: if user types '2x', sympy needs '2*x'
        # simpler approach: just assume user types '*' for now.
        
        expr = sp.sympify(equation_str)
        solution = sp.solve(expr, x)
        
        return f"x = {solution}"
    except Exception as e:
        return "Algebra Error"