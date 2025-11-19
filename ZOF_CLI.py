#!/usr/bin/env python3
"""
Zero of Functions (ZOF) Solver - Command Line Interface
Implements six numerical methods for finding roots of nonlinear equations.
"""

import sympy as sp
import sys
from typing import Callable, Tuple, List, Dict, Any


class ZOFSolver:
    """Root-finding methods for nonlinear equations."""
    
    def __init__(self):
        self.x = sp.Symbol('x')
        self.iteration_data = []
    
    def parse_function(self, expr_str: str) -> Tuple[Callable, Callable]:
        """Parse string expression and return callable function and its derivative."""
        try:
            expr = sp.sympify(expr_str)
            f = sp.lambdify(self.x, expr, 'numpy')
            df = sp.lambdify(self.x, sp.diff(expr, self.x), 'numpy')
            return f, df
        except Exception as e:
            raise ValueError(f"Invalid expression: {e}")
    
    def parse_g_function(self, expr_str: str) -> Callable:
        """Parse string expression for fixed point iteration."""
        try:
            expr = sp.sympify(expr_str)
            g = sp.lambdify(self.x, expr, 'numpy')
            return g
        except Exception as e:
            raise ValueError(f"Invalid expression: {e}")
    
    def bisection_method(self, f: Callable, a: float, b: float, 
                        tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """
        Bisection Method: Finds root in interval [a,b] where f(a)*f(b) < 0.
        """
        self.iteration_data = []
        
        fa = f(a)
        fb = f(b)
        
        if fa * fb > 0:
            return {
                'success': False,
                'message': 'f(a) and f(b) must have opposite signs',
                'iterations': 0
            }
        
        print(f"\n{'Iter':<6} {'a':<12} {'b':<12} {'c':<12} {'f(c)':<12} {'Error':<12}")
        print("-" * 78)
        
        for i in range(1, max_iter + 1):
            c = (a + b) / 2
            fc = f(c)
            error = (b - a) / 2
            
            iter_info = {
                'iteration': i,
                'a': a,
                'b': b,
                'c': c,
                'fc': fc,
                'error': error
            }
            self.iteration_data.append(iter_info)
            
            print(f"{i:<6} {a:<12.6f} {b:<12.6f} {c:<12.6f} {fc:<12.6e} {error:<12.6e}")
            
            if abs(fc) < tol or error < tol:
                return {
                    'success': True,
                    'root': c,
                    'f_root': fc,
                    'error': error,
                    'iterations': i,
                    'data': self.iteration_data
                }
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
        
        return {
            'success': False,
            'message': 'Maximum iterations reached',
            'root': c,
            'error': error,
            'iterations': max_iter,
            'data': self.iteration_data
        }
    
    def regula_falsi_method(self, f: Callable, a: float, b: float, 
                           tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """
        Regula Falsi (False Position) Method: Uses linear interpolation.
        """
        self.iteration_data = []
        
        fa = f(a)
        fb = f(b)
        
        if fa * fb > 0:
            return {
                'success': False,
                'message': 'f(a) and f(b) must have opposite signs',
                'iterations': 0
            }
        
        print(f"\n{'Iter':<6} {'a':<12} {'b':<12} {'c':<12} {'f(c)':<12} {'Error':<12}")
        print("-" * 78)
        
        c_old = a
        
        for i in range(1, max_iter + 1):
            c = b - (fb * (b - a)) / (fb - fa)
            fc = f(c)
            error = abs(c - c_old) if i > 1 else abs(b - a)
            
            iter_info = {
                'iteration': i,
                'a': a,
                'b': b,
                'c': c,
                'fc': fc,
                'error': error
            }
            self.iteration_data.append(iter_info)
            
            print(f"{i:<6} {a:<12.6f} {b:<12.6f} {c:<12.6f} {fc:<12.6e} {error:<12.6e}")
            
            if abs(fc) < tol or error < tol:
                return {
                    'success': True,
                    'root': c,
                    'f_root': fc,
                    'error': error,
                    'iterations': i,
                    'data': self.iteration_data
                }
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
            
            c_old = c
        
        return {
            'success': False,
            'message': 'Maximum iterations reached',
            'root': c,
            'error': error,
            'iterations': max_iter,
            'data': self.iteration_data
        }
    
    def secant_method(self, f: Callable, x0: float, x1: float, 
                     tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """
        Secant Method: Uses secant line approximation.
        """
        self.iteration_data = []
        
        print(f"\n{'Iter':<6} {'x_n':<12} {'f(x_n)':<12} {'Error':<12}")
        print("-" * 48)
        
        fx0 = f(x0)
        fx1 = f(x1)
        
        for i in range(1, max_iter + 1):
            if abs(fx1 - fx0) < 1e-12:
                return {
                    'success': False,
                    'message': 'Division by zero: f(x1) - f(x0) too small',
                    'iterations': i - 1
                }
            
            x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
            fx2 = f(x2)
            error = abs(x2 - x1)
            
            iter_info = {
                'iteration': i,
                'x': x2,
                'fx': fx2,
                'error': error
            }
            self.iteration_data.append(iter_info)
            
            print(f"{i:<6} {x2:<12.6f} {fx2:<12.6e} {error:<12.6e}")
            
            if abs(fx2) < tol or error < tol:
                return {
                    'success': True,
                    'root': x2,
                    'f_root': fx2,
                    'error': error,
                    'iterations': i,
                    'data': self.iteration_data
                }
            
            x0, fx0 = x1, fx1
            x1, fx1 = x2, fx2
        
        return {
            'success': False,
            'message': 'Maximum iterations reached',
            'root': x2,
            'error': error,
            'iterations': max_iter,
            'data': self.iteration_data
        }
    
    def newton_raphson_method(self, f: Callable, df: Callable, x0: float, 
                             tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """
        Newton-Raphson Method: Uses derivative for fast convergence.
        """
        self.iteration_data = []
        
        print(f"\n{'Iter':<6} {'x_n':<12} {'f(x_n)':<12} {'f\'(x_n)':<12} {'Error':<12}")
        print("-" * 60)
        
        x = x0
        
        for i in range(1, max_iter + 1):
            fx = f(x)
            dfx = df(x)
            
            if abs(dfx) < 1e-12:
                return {
                    'success': False,
                    'message': 'Derivative too close to zero',
                    'iterations': i - 1
                }
            
            x_new = x - fx / dfx
            error = abs(x_new - x)
            
            iter_info = {
                'iteration': i,
                'x': x_new,
                'fx': fx,
                'dfx': dfx,
                'error': error
            }
            self.iteration_data.append(iter_info)
            
            print(f"{i:<6} {x_new:<12.6f} {fx:<12.6e} {dfx:<12.6e} {error:<12.6e}")
            
            if abs(fx) < tol or error < tol:
                return {
                    'success': True,
                    'root': x_new,
                    'f_root': f(x_new),
                    'error': error,
                    'iterations': i,
                    'data': self.iteration_data
                }
            
            x = x_new
        
        return {
            'success': False,
            'message': 'Maximum iterations reached',
            'root': x,
            'error': error,
            'iterations': max_iter,
            'data': self.iteration_data
        }
    
    def fixed_point_iteration(self, g: Callable, x0: float, 
                             tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """
        Fixed Point Iteration: Solves x = g(x).
        """
        self.iteration_data = []
        
        print(f"\n{'Iter':<6} {'x_n':<12} {'g(x_n)':<12} {'Error':<12}")
        print("-" * 48)
        
        x = x0
        
        for i in range(1, max_iter + 1):
            x_new = g(x)
            error = abs(x_new - x)
            
            iter_info = {
                'iteration': i,
                'x': x,
                'gx': x_new,
                'error': error
            }
            self.iteration_data.append(iter_info)
            
            print(f"{i:<6} {x:<12.6f} {x_new:<12.6f} {error:<12.6e}")
            
            if error < tol:
                return {
                    'success': True,
                    'root': x_new,
                    'error': error,
                    'iterations': i,
                    'data': self.iteration_data
                }
            
            x = x_new
        
        return {
            'success': False,
            'message': 'Maximum iterations reached (possible divergence)',
            'root': x,
            'error': error,
            'iterations': max_iter,
            'data': self.iteration_data
        }
    
    def modified_secant_method(self, f: Callable, x0: float, delta: float = 0.01, 
                              tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """
        Modified Secant Method: Uses numerical derivative approximation.
        """
        self.iteration_data = []
        
        print(f"\n{'Iter':<6} {'x_n':<12} {'f(x_n)':<12} {'f\'(x_n)':<12} {'Error':<12}")
        print("-" * 60)
        
        x = x0
        
        for i in range(1, max_iter + 1):
            fx = f(x)
            fx_delta = f(x + delta * x) if x != 0 else f(x + delta)
            dfx_approx = (fx_delta - fx) / (delta * x if x != 0 else delta)
            
            if abs(dfx_approx) < 1e-12:
                return {
                    'success': False,
                    'message': 'Approximate derivative too close to zero',
                    'iterations': i - 1
                }
            
            x_new = x - fx / dfx_approx
            error = abs(x_new - x)
            
            iter_info = {
                'iteration': i,
                'x': x_new,
                'fx': fx,
                'dfx_approx': dfx_approx,
                'error': error
            }
            self.iteration_data.append(iter_info)
            
            print(f"{i:<6} {x_new:<12.6f} {fx:<12.6e} {dfx_approx:<12.6e} {error:<12.6e}")
            
            if abs(fx) < tol or error < tol:
                return {
                    'success': True,
                    'root': x_new,
                    'f_root': f(x_new),
                    'error': error,
                    'iterations': i,
                    'data': self.iteration_data
                }
            
            x = x_new
        
        return {
            'success': False,
            'message': 'Maximum iterations reached',
            'root': x,
            'error': error,
            'iterations': max_iter,
            'data': self.iteration_data
        }


def print_menu():
    """Display method selection menu."""
    print("\n" + "=" * 60)
    print(" Zero of Functions (ZOF) Solver - CLI")
    print("=" * 60)
    print("\nSelect a numerical method:")
    print("  1. Bisection Method")
    print("  2. Regula Falsi (False Position) Method")
    print("  3. Secant Method")
    print("  4. Newton-Raphson Method")
    print("  5. Fixed Point Iteration Method")
    print("  6. Modified Secant Method")
    print("  0. Exit")
    print("-" * 60)


def get_float_input(prompt: str) -> float:
    """Get validated float input from user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """Main CLI interface."""
    solver = ZOFSolver()
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (0-6): ").strip()
        
        if choice == '0':
            print("\nExiting ZOF Solver. Goodbye!")
            sys.exit(0)
        
        if choice not in ['1', '2', '3', '4', '5', '6']:
            print("\nInvalid choice. Please select 0-6.")
            continue
        
        print("\n" + "-" * 60)
        
        # Common inputs
        if choice == '5':
            # Fixed point needs g(x) instead of f(x)
            print("Fixed Point Iteration solves x = g(x)")
            func_str = input("Enter g(x) expression (e.g., 'sqrt(10/(4+x))' or 'cos(x)'): ").strip()
            try:
                g = solver.parse_g_function(func_str)
            except ValueError as e:
                print(f"\nError: {e}")
                continue
        else:
            func_str = input("Enter f(x) expression (e.g., 'x**3 - 2*x - 5'): ").strip()
            try:
                f, df = solver.parse_function(func_str)
            except ValueError as e:
                print(f"\nError: {e}")
                continue
        
        tol = get_float_input("Enter tolerance (e.g., 1e-6): ")
        max_iter = int(get_float_input("Enter maximum iterations (e.g., 100): "))
        
        # Method-specific inputs and execution
        result = None
        
        if choice == '1':  # Bisection
            a = get_float_input("Enter left endpoint a: ")
            b = get_float_input("Enter right endpoint b: ")
            result = solver.bisection_method(f, a, b, tol, max_iter)
        
        elif choice == '2':  # Regula Falsi
            a = get_float_input("Enter left endpoint a: ")
            b = get_float_input("Enter right endpoint b: ")
            result = solver.regula_falsi_method(f, a, b, tol, max_iter)
        
        elif choice == '3':  # Secant
            x0 = get_float_input("Enter first initial guess x0: ")
            x1 = get_float_input("Enter second initial guess x1: ")
            result = solver.secant_method(f, x0, x1, tol, max_iter)
        
        elif choice == '4':  # Newton-Raphson
            x0 = get_float_input("Enter initial guess x0: ")
            result = solver.newton_raphson_method(f, df, x0, tol, max_iter)
        
        elif choice == '5':  # Fixed Point
            x0 = get_float_input("Enter initial guess x0: ")
            result = solver.fixed_point_iteration(g, x0, tol, max_iter)
        
        elif choice == '6':  # Modified Secant
            x0 = get_float_input("Enter initial guess x0: ")
            delta = get_float_input("Enter delta for perturbation (e.g., 0.01): ")
            result = solver.modified_secant_method(f, x0, delta, tol, max_iter)
        
        # Display results
        print("\n" + "=" * 60)
        print(" RESULTS")
        print("=" * 60)
        
        if result['success']:
            print(f"✓ Root found successfully!")
            print(f"  Estimated root: {result['root']:.10f}")
            if 'f_root' in result:
                print(f"  f(root): {result['f_root']:.6e}")
            print(f"  Final error: {result['error']:.6e}")
            print(f"  Iterations: {result['iterations']}")
        else:
            print(f"✗ {result['message']}")
            if 'root' in result:
                print(f"  Last estimate: {result['root']:.10f}")
                print(f"  Last error: {result.get('error', 'N/A')}")
            print(f"  Iterations: {result['iterations']}")
        
        print("=" * 60)
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
