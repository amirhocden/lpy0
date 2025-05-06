import matplotlib.pyplot as plt
import numpy as np
import re

class LinePy:
    def __init__(self):
        pass

    @staticmethod
    def draw_line_equation(equation: str):
        equation = equation.strip().lower().replace(" ", "")

        x = np.linspace(-10, 10, 100)
        y = np.linspace(-10, 10, 100)

        plt.axhline(0, color='red', linewidth=1.2)
        plt.axvline(0, color='red', linewidth=1.2)

        if equation.startswith("x="):
            try:
                x_val = float(equation[2:])
                y_vals = np.linspace(-10, 10, 100)
                x_vals = np.full_like(y_vals, x_val)
                plt.plot(x_vals, y_vals, label=equation)
            except ValueError as e:
                print(f"Error parsing x= equation: {e}")
                return

        elif equation.startswith("y="):
            try:
                expression = equation[2:]
                if re.fullmatch(r"-?\d+(\.\d+)?", expression):
                    y_val = float(expression)
                    x_vals = np.linspace(-10, 10, 100)
                    y_vals = np.full_like(x_vals, y_val)
                    plt.plot(x_vals, y_vals, label=equation)
                else:
                    func = eval(f"lambda x: {expression}")
                    y_vals = func(x)
                    plt.plot(x, y_vals, label=equation)
            except Exception as e:
                print(f"Error evaluating y= equation: {e}")
                return

        else:
            print("Equation must start with 'y=' or 'x='")
            return

        plt.title("Graph of the Line")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.legend()
        plt.grid(True)
        plt.show()

    @staticmethod
    def solve_linear_equation(a, b, c):
        try:
            return (c - b) / a
        except ZeroDivisionError:
            print("Error: Division by zero.")
            return None

    @staticmethod
    def plot_multiple_lines(equations):
        x = np.linspace(-10, 10, 100)
        y = np.linspace(-10, 10, 100)
        all_y = []

        plt.axhline(0, color='red', linewidth=1.2)
        plt.axvline(0, color='red', linewidth=1.2)

        for eq in equations:
            eq = eq.strip().lower().replace(" ", "")
            if eq.startswith("x="):
                try:
                    x_val = float(eq[2:])
                    y_vals = np.linspace(-10, 10, 100)
                    x_vals = np.full_like(y_vals, x_val)
                    plt.plot(x_vals, y_vals, label=eq)
                except Exception as e:
                    print(f"Error parsing '{eq}': {e}")
                    continue
            elif eq.startswith("y="):
                try:
                    expression = eq[2:]
                    if re.fullmatch(r"-?\d+(\.\d+)?", expression):
                        y_val = float(expression)
                        x_vals = np.linspace(-10, 10, 100)
                        y_vals = np.full_like(x_vals, y_val)
                        plt.plot(x_vals, y_vals, label=eq)
                    else:
                        func = eval(f"lambda x: {expression}")
                        y_vals = func(x)
                        all_y.extend(y_vals)
                        plt.plot(x, y_vals, label=eq)
                except Exception as e:
                    print(f"Error evaluating '{eq}': {e}")
                    continue
            else:
                print(f"Invalid equation format: {eq}")

        if all_y:
            y_min, y_max = min(all_y), max(all_y)
            margin = abs(y_max - y_min) * 0.2
            plt.ylim(y_min - margin, y_max + margin)
        plt.xlim(-10, 10)

        plt.title("Multiple Line Plots")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.legend()
        plt.grid(True)
        plt.show()
