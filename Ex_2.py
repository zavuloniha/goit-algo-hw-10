import numpy as np
import scipy.integrate as spi
from Ex_2_chart import func, a, b, y_min, y_max


def monte_carlo_integrate(func, a, b, y_min, y_max, num_points):
    x = np.random.uniform(a, b, num_points)
    y = np.random.uniform(y_min, y_max, num_points)
    under_curve = np.sum(y < func(x))
    area = (b - a) * (y_max - y_min) * (under_curve / num_points)

    return area

if __name__ == "__main__":
    result, error = spi.quad(func, a, b) 
    mc_result = monte_carlo_integrate(func, a, b, y_min, y_max, 1_000_000)
    print("Значення інтеграла обчислене за допомогою методу Монте-Карло: ",mc_result)
    print("Перевірка обчисленя інтеграла за допомогою функції quad: ", result)
    

