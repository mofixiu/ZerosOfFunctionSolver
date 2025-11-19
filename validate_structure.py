#!/usr/bin/env python3
"""
Simple syntax check and structure validation for ZOF Solver
"""

print("Checking ZOF_CLI.py structure...")
with open('ZOF_CLI.py', 'r') as f:
    content = f.read()
    # Check for key methods
    methods = [
        'bisection_method',
        'regula_falsi_method', 
        'secant_method',
        'newton_raphson_method',
        'fixed_point_iteration',
        'modified_secant_method'
    ]
    
    for method in methods:
        if f'def {method}' in content:
            print(f"  ✓ {method} found")
        else:
            print(f"  ✗ {method} NOT FOUND")

print("\nChecking app.py structure...")
with open('app.py', 'r') as f:
    content = f.read()
    checks = [
        ("Flask app initialization", "app = Flask(__name__)"),
        ("Index route", "@app.route('/')"),
        ("Solve route", "@app.route('/solve'"),
        ("Run server", "app.run(")
    ]
    
    for name, check in checks:
        if check in content:
            print(f"  ✓ {name}")
        else:
            print(f"  ✗ {name} NOT FOUND")

print("\nChecking file structure...")
import os
files = [
    'ZOF_CLI.py',
    'app.py',
    'requirements.txt',
    'README.md',
    'ZOF_hosted_webGUI_link.txt',
    'templates/index.html',
    'static/style.css'
]

for file in files:
    if os.path.exists(file):
        print(f"  ✓ {file}")
    else:
        print(f"  ✗ {file} NOT FOUND")

print("\n" + "="*60)
print("Structure validation complete!")
print("="*60)
print("\nNext steps:")
print("1. Install dependencies: pip install -r requirements.txt")
print("2. Test CLI: python ZOF_CLI.py")
print("3. Test Web GUI: python app.py (then visit http://localhost:5000)")
print("4. Deploy to Render/PythonAnywhere")
print("5. Update ZOF_hosted_webGUI_link.txt with your info")
