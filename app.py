"""
Zero of Functions (ZOF) Solver - Flask Web Application
"""

from flask import Flask, render_template, request, jsonify
import sympy as sp
from typing import Callable, Tuple, Dict, Any
import traceback

app = Flask(__name__)


class ZOFSolverWeb:
    """Root-finding methods for web interface."""
    
    def __init__(self):
        self.x = sp.Symbol('x')
    
    def parse_function(self, expr_str: str) -> Tuple[Callable, Callable]:
        """Parse string expression and return callable function and its derivative."""
        expr = sp.sympify(expr_str)
        f = sp.lambdify(self.x, expr, 'numpy')
        df = sp.lambdify(self.x, sp.diff(expr, self.x), 'numpy')
        return f, df
    
    def parse_g_function(self, expr_str: str) -> Callable:
        """Parse string expression for fixed point iteration."""
        expr = sp.sympify(expr_str)
        g = sp.lambdify(self.x, expr, 'numpy')
        return g
    
    def bisection_method(self, f: Callable, a: float, b: float, 
                        tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """Bisection Method."""
        iterations = []
        fa = f(a)
        fb = f(b)
        
        if fa * fb > 0:
            return {
                'success': False,
                'message': 'f(a) and f(b) must have opposite signs',
                'iterations': []
            }
        
        for i in range(1, max_iter + 1):
            c = (a + b) / 2
            fc = f(c)
            error = (b - a) / 2
            
            iterations.append({
                'iteration': i,
                'a': round(a, 8),
                'b': round(b, 8),
                'c': round(c, 8),
                'fc': f"{fc:.6e}",
                'error': f"{error:.6e}"
            })
            
            if abs(fc) < tol or error < tol:
                return {
                    'success': True,
                    'root': round(c, 10),
                    'f_root': f"{fc:.6e}",
                    'error': f"{error:.6e}",
                    'iterations': i,
                    'data': iterations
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
            'root': round(c, 10),
            'error': f"{error:.6e}",
            'iterations': max_iter,
            'data': iterations
        }
    
    def regula_falsi_method(self, f: Callable, a: float, b: float, 
                           tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """Regula Falsi Method."""
        iterations = []
        fa = f(a)
        fb = f(b)
        
        if fa * fb > 0:
            return {
                'success': False,
                'message': 'f(a) and f(b) must have opposite signs',
                'iterations': []
            }
        
        c_old = a
        
        for i in range(1, max_iter + 1):
            c = b - (fb * (b - a)) / (fb - fa)
            fc = f(c)
            error = abs(c - c_old) if i > 1 else abs(b - a)
            
            iterations.append({
                'iteration': i,
                'a': round(a, 8),
                'b': round(b, 8),
                'c': round(c, 8),
                'fc': f"{fc:.6e}",
                'error': f"{error:.6e}"
            })
            
            if abs(fc) < tol or error < tol:
                return {
                    'success': True,
                    'root': round(c, 10),
                    'f_root': f"{fc:.6e}",
                    'error': f"{error:.6e}",
                    'iterations': i,
                    'data': iterations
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
            'root': round(c, 10),
            'error': f"{error:.6e}",
            'iterations': max_iter,
            'data': iterations
        }
    
    def secant_method(self, f: Callable, x0: float, x1: float, 
                     tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """Secant Method."""
        iterations = []
        fx0 = f(x0)
        fx1 = f(x1)
        
        for i in range(1, max_iter + 1):
            if abs(fx1 - fx0) < 1e-12:
                return {
                    'success': False,
                    'message': 'Division by zero: f(x1) - f(x0) too small',
                    'iterations': iterations
                }
            
            x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
            fx2 = f(x2)
            error = abs(x2 - x1)
            
            iterations.append({
                'iteration': i,
                'x': round(x2, 8),
                'fx': f"{fx2:.6e}",
                'error': f"{error:.6e}"
            })
            
            if abs(fx2) < tol or error < tol:
                return {
                    'success': True,
                    'root': round(x2, 10),
                    'f_root': f"{fx2:.6e}",
                    'error': f"{error:.6e}",
                    'iterations': i,
                    'data': iterations
                }
            
            x0, fx0 = x1, fx1
            x1, fx1 = x2, fx2
        
        return {
            'success': False,
            'message': 'Maximum iterations reached',
            'root': round(x2, 10),
            'error': f"{error:.6e}",
            'iterations': max_iter,
            'data': iterations
        }
    
    def newton_raphson_method(self, f: Callable, df: Callable, x0: float, 
                             tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """Newton-Raphson Method."""
        iterations = []
        x = x0
        
        for i in range(1, max_iter + 1):
            fx = f(x)
            dfx = df(x)
            
            if abs(dfx) < 1e-12:
                return {
                    'success': False,
                    'message': 'Derivative too close to zero',
                    'iterations': iterations
                }
            
            x_new = x - fx / dfx
            error = abs(x_new - x)
            
            iterations.append({
                'iteration': i,
                'x': round(x_new, 8),
                'fx': f"{fx:.6e}",
                'dfx': f"{dfx:.6e}",
                'error': f"{error:.6e}"
            })
            
            if abs(fx) < tol or error < tol:
                return {
                    'success': True,
                    'root': round(x_new, 10),
                    'f_root': f"{f(x_new):.6e}",
                    'error': f"{error:.6e}",
                    'iterations': i,
                    'data': iterations
                }
            
            x = x_new
        
        return {
            'success': False,
            'message': 'Maximum iterations reached',
            'root': round(x, 10),
            'error': f"{error:.6e}",
            'iterations': max_iter,
            'data': iterations
        }
    
    def fixed_point_iteration(self, g: Callable, x0: float, 
                             tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """Fixed Point Iteration."""
        iterations = []
        x = x0
        
        for i in range(1, max_iter + 1):
            x_new = g(x)
            error = abs(x_new - x)
            
            iterations.append({
                'iteration': i,
                'x': round(x, 8),
                'gx': round(x_new, 8),
                'error': f"{error:.6e}"
            })
            
            if error < tol:
                return {
                    'success': True,
                    'root': round(x_new, 10),
                    'error': f"{error:.6e}",
                    'iterations': i,
                    'data': iterations
                }
            
            x = x_new
        
        return {
            'success': False,
            'message': 'Maximum iterations reached (possible divergence)',
            'root': round(x, 10),
            'error': f"{error:.6e}",
            'iterations': max_iter,
            'data': iterations
        }
    
    def modified_secant_method(self, f: Callable, x0: float, delta: float = 0.01, 
                              tol: float = 1e-6, max_iter: int = 100) -> Dict[str, Any]:
        """Modified Secant Method."""
        iterations = []
        x = x0
        
        for i in range(1, max_iter + 1):
            fx = f(x)
            fx_delta = f(x + delta * x) if x != 0 else f(x + delta)
            dfx_approx = (fx_delta - fx) / (delta * x if x != 0 else delta)
            
            if abs(dfx_approx) < 1e-12:
                return {
                    'success': False,
                    'message': 'Approximate derivative too close to zero',
                    'iterations': iterations
                }
            
            x_new = x - fx / dfx_approx
            error = abs(x_new - x)
            
            iterations.append({
                'iteration': i,
                'x': round(x_new, 8),
                'fx': f"{fx:.6e}",
                'dfx_approx': f"{dfx_approx:.6e}",
                'error': f"{error:.6e}"
            })
            
            if abs(fx) < tol or error < tol:
                return {
                    'success': True,
                    'root': round(x_new, 10),
                    'f_root': f"{f(x_new):.6e}",
                    'error': f"{error:.6e}",
                    'iterations': i,
                    'data': iterations
                }
            
            x = x_new
        
        return {
            'success': False,
            'message': 'Maximum iterations reached',
            'root': round(x, 10),
            'error': f"{error:.6e}",
            'iterations': max_iter,
            'data': iterations
        }


@app.route('/')
def index():
    """Render main page."""
    return render_template('index.html')


@app.route('/solve', methods=['POST'])
def solve():
    """Handle solve requests."""
    try:
        data = request.json
        method = data.get('method')
        func_expr = data.get('function')
        tol = float(data.get('tolerance', 1e-6))
        max_iter = int(data.get('max_iterations', 100))
        
        solver = ZOFSolverWeb()
        
        # Method-specific parameters and execution
        if method == 'bisection':
            f, _ = solver.parse_function(func_expr)
            a = float(data.get('a'))
            b = float(data.get('b'))
            result = solver.bisection_method(f, a, b, tol, max_iter)
        
        elif method == 'regula_falsi':
            f, _ = solver.parse_function(func_expr)
            a = float(data.get('a'))
            b = float(data.get('b'))
            result = solver.regula_falsi_method(f, a, b, tol, max_iter)
        
        elif method == 'secant':
            f, _ = solver.parse_function(func_expr)
            x0 = float(data.get('x0'))
            x1 = float(data.get('x1'))
            result = solver.secant_method(f, x0, x1, tol, max_iter)
        
        elif method == 'newton_raphson':
            f, df = solver.parse_function(func_expr)
            x0 = float(data.get('x0'))
            result = solver.newton_raphson_method(f, df, x0, tol, max_iter)
        
        elif method == 'fixed_point':
            g = solver.parse_g_function(func_expr)
            x0 = float(data.get('x0'))
            result = solver.fixed_point_iteration(g, x0, tol, max_iter)
        
        elif method == 'modified_secant':
            f, _ = solver.parse_function(func_expr)
            x0 = float(data.get('x0'))
            delta = float(data.get('delta', 0.01))
            result = solver.modified_secant_method(f, x0, delta, tol, max_iter)
        
        else:
            return jsonify({'error': 'Invalid method selected'}), 400
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': f'Error: {str(e)}', 'traceback': traceback.format_exc()}), 400


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
