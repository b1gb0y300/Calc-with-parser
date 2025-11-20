import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

def plot_function(func: callable, x_min: float, x_max: float, num_points: int = 1000):
    """
    Строит график функции в диапазоне [x_min, x_max].
    """
    if x_min >= x_max:
        raise ValueError("x_min должен быть меньше x_max")
    
    x = np.linspace(x_min, x_max, num_points)
    try:
        y = func(x)
    except Exception as e:
        raise RuntimeError(f"Ошибка вычисления функции: {str(e)}")
    
    plt.figure()
    plt.plot(x, y)
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.title('График функции')
    plt.grid(True)
    
    # Отключаем научную нотацию для осей
    plt.gca().yaxis.set_major_formatter(ScalarFormatter(useMathText=True))
    plt.gca().ticklabel_format(style='plain', axis='y')
    
    # Автоматически подбираем наилучший формат
    plt.ticklabel_format(useOffset=False)
    
    plt.tight_layout()
    plt.show()