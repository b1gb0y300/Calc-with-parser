import sympy as sp

def parse_function(expression: str) -> callable:
    """
    Парсит строку в sympy-выражение и возвращает callable-функцию.
    """
    x = sp.symbols('x')
    try:
        expr = sp.sympify(expression)
        func = sp.lambdify(x, expr, 'numpy')
        return func
    except Exception as e:
        raise ValueError(f"Ошибка парсинга: {str(e)}")