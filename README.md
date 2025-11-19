# Zero of Functions (ZOF) Solver

A comprehensive Python application implementing six numerical methods for finding zeros (roots) of nonlinear equations, with both CLI and Web GUI interfaces.

## Features

- **Six Numerical Methods:**

  1. Bisection Method
  2. Regula Falsi (False Position) Method
  3. Secant Method
  4. Newton-Raphson Method
  5. Fixed Point Iteration Method
  6. Modified Secant Method

- **Two Interfaces:**

  - Command-Line Interface (CLI) for terminal-based usage
  - Web GUI built with Flask for browser-based interaction

- **Comprehensive Output:**
  - Iteration-by-iteration details
  - Function evaluations
  - Error estimates
  - Final root and convergence information

## Project Structure

```
ZerosOfFunctionSolverAssignment/
├── ZOF_CLI.py                 # Command-line interface
├── app.py                     # Flask web application
├── requirements.txt           # Python dependencies
├── vercel.json                # Vercel deployment config
├── templates/
│   └── index.html            # Web interface template
├── static/
│   └── style.css             # Web interface styling
├── README.md                 # This file
└── ZOF_hosted_webGUI_link.txt # Deployment information
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or download this project:**

   ```bash
   cd ZerosOfFunctionSolverAssignment
   ```

2. **Create a virtual environment (recommended):**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command-Line Interface (CLI)

Run the CLI application:

```bash
python ZOF_CLI.py
```

**Example workflow:**

1. Select a method (1-6)
2. Enter the function expression (e.g., `x**3 - 2*x - 5`)
3. Enter tolerance and max iterations
4. Provide method-specific parameters:
   - **Bisection/Regula Falsi:** interval endpoints `a` and `b`
   - **Secant:** two initial guesses `x0` and `x1`
   - **Newton-Raphson:** one initial guess `x0`
   - **Fixed Point:** g(x) expression and initial guess `x0`
   - **Modified Secant:** initial guess `x0` and delta value
5. View iteration details and final result

**Function Syntax:**

- Powers: `x**2`, `x**3`
- Square root: `sqrt(x)`
- Trigonometric: `sin(x)`, `cos(x)`, `tan(x)`
- Exponential/Log: `exp(x)`, `log(x)`
- Example: `x**3 - 2*x - 5`, `cos(x) - x`, `exp(-x) - x`

### Web GUI

1. **Start the Flask server:**

   ```bash
   python app.py
   ```

2. **Open your browser:**

   ```
   http://localhost:5000
   ```

3. **Use the interface:**
   - Select a numerical method from the dropdown
   - Enter the function expression
   - Set tolerance and max iterations
   - Fill in method-specific parameters
   - Click "Calculate Root" to see results

## Example Problems

### Example 1: Bisection Method

- **Function:** `x**3 - 2*x - 5`
- **Interval:** a = 2, b = 3
- **Tolerance:** 1e-6
- **Expected Root:** ~2.0946

### Example 2: Newton-Raphson

- **Function:** `x**2 - 4`
- **Initial guess:** x0 = 1
- **Tolerance:** 1e-6
- **Expected Root:** 2.0

### Example 3: Fixed Point Iteration

- **g(x):** `sqrt(10/(4+x))`
- **Initial guess:** x0 = 1.5
- **Tolerance:** 1e-6
- **Expected Root:** ~1.3652

## Deployment

### Deploying to Vercel (Recommended)

1. **Create a Vercel account** at https://vercel.com

2. **Install Vercel CLI** (optional):

   ```bash
   npm install -g vercel
   ```

3. **Push your code to GitHub:**

   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

4. **Deploy via Vercel Dashboard:**

   - Go to https://vercel.com/new
   - Import your GitHub repository
   - Vercel will auto-detect the `vercel.json` configuration
   - Click "Deploy"

5. **Or deploy via CLI:**

   ```bash
   vercel --prod
   ```

6. **Access your app** at the provided URL (e.g., `https://your-project.vercel.app`)

**Note:** The `vercel.json` file is already configured for Flask deployment.

### Deploying to Render.com

1. **Create a Render account** at https://render.com

2. **Create a new Web Service:**

   - Connect your GitHub repository
   - Select "Web Service"
   - Choose the repository

3. **Configure the service:**

   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment:** Python 3

4. **Deploy** and wait for the build to complete

5. **Access your app** at the provided URL (e.g., `https://your-app.onrender.com`)

### Deploying to PythonAnywhere

1. **Create account** at https://www.pythonanywhere.com

2. **Upload your files** via Files tab or Git

3. **Create a new web app:**

   - Choose Flask
   - Select Python version
   - Set source code directory

4. **Configure WSGI file:**

   ```python
   import sys
   path = '/home/yourusername/ZerosOfFunctionSolverAssignment'
   if path not in sys.path:
       sys.path.append(path)

   from app import app as application
   ```

5. **Install requirements** in Bash console:

   ```bash
   pip install --user -r requirements.txt
   ```

6. **Reload** the web app and visit your URL

### Deploying to Streamlit Cloud (Alternative)

If you prefer Streamlit over Flask, convert `app.py` to use Streamlit and deploy:

1. Push to GitHub
2. Go to https://streamlit.io/cloud
3. Connect repository and deploy

## Dependencies

- **flask** (3.0.0): Web framework for GUI
- **sympy** (1.12): Symbolic mathematics for parsing expressions
- **numpy** (1.26.2): Numerical computations
- **gunicorn** (21.2.0): Production WSGI server

## Testing

Test the CLI with various functions:

```bash
# Test Bisection with x^3 - 2x - 5
python ZOF_CLI.py
# Select: 1 (Bisection)
# Enter: x**3 - 2*x - 5
# a: 2, b: 3
# tolerance: 1e-6, max_iter: 100

# Test Newton-Raphson with cos(x) - x
python ZOF_CLI.py
# Select: 4 (Newton-Raphson)
# Enter: cos(x) - x
# x0: 0.5
# tolerance: 1e-6, max_iter: 100
```

Test the web app locally:

```bash
python app.py
# Open http://localhost:5000 in browser
# Try various methods with test functions
```

## Troubleshooting

**Import errors:**

```bash
pip install --upgrade -r requirements.txt
```

**Flask not starting:**

- Check if port 5000 is available
- Try changing port in `app.py`: `app.run(port=5001)`

**Function parsing errors:**

- Use Python syntax: `**` for powers, not `^`
- Use `sqrt(x)` not `√x`
- Parentheses matter: `sin(x**2)` not `sin x^2`

## Contributing

This is an academic project for CSC431 - Numerical Methods at Covenant University.

## License

Educational use only.

## Authors

Created for CSC431 Project - Covenant University, 2025/2026 Session.

## Acknowledgments

- Numerical methods theory from course materials
- Flask documentation
- SymPy for symbolic mathematics
