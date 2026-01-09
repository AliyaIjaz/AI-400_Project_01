#!/usr/bin/env python3
"""
Python Code Analyzer

This script analyzes Python code and provides feedback on:
- Code quality and style
- Complexity metrics
- Common issues and suggestions
"""

import ast
import sys
from pathlib import Path
from collections import defaultdict


class CodeAnalyzer(ast.NodeVisitor):
    """Analyze Python code using AST"""

    def __init__(self):
        self.stats = {
            'functions': 0,
            'classes': 0,
            'lines': 0,
            'imports': 0,
            'docstrings': 0,
        }
        self.issues = []
        self.function_names = []
        self.variable_names = []
        self.class_names = []

    def visit_FunctionDef(self, node):
        """Visit function definitions"""
        self.stats['functions'] += 1
        self.function_names.append(node.name)

        # Check for docstring
        if not ast.get_docstring(node):
            self.issues.append(
                f"Function '{node.name}' at line {node.lineno} "
                "is missing a docstring"
            )
        else:
            self.stats['docstrings'] += 1

        # Check function name convention (snake_case)
        if not node.name.islower() or not all(
            c.isalnum() or c == '_' for c in node.name
        ):
            self.issues.append(
                f"Function '{node.name}' at line {node.lineno} "
                "doesn't follow snake_case naming convention"
            )

        # Check for too many arguments
        if len(node.args.args) > 5:
            self.issues.append(
                f"Function '{node.name}' at line {node.lineno} "
                f"has too many arguments ({len(node.args.args)})"
            )

        self.generic_visit(node)

    def visit_ClassDef(self, node):
        """Visit class definitions"""
        self.stats['classes'] += 1
        self.class_names.append(node.name)

        # Check for docstring
        if not ast.get_docstring(node):
            self.issues.append(
                f"Class '{node.name}' at line {node.lineno} "
                "is missing a docstring"
            )
        else:
            self.stats['docstrings'] += 1

        # Check class name convention (PascalCase)
        if not node.name[0].isupper():
            self.issues.append(
                f"Class '{node.name}' at line {node.lineno} "
                "doesn't follow PascalCase naming convention"
            )

        self.generic_visit(node)

    def visit_Import(self, node):
        """Visit import statements"""
        self.stats['imports'] += len(node.names)
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        """Visit from...import statements"""
        self.stats['imports'] += len(node.names)
        self.generic_visit(node)


def analyze_file(filepath):
    """Analyze a Python file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            source = f.read()

        # Parse the source code
        tree = ast.parse(source, filename=str(filepath))

        # Create analyzer and visit tree
        analyzer = CodeAnalyzer()
        analyzer.visit(tree)

        # Count lines
        lines = source.split('\n')
        analyzer.stats['lines'] = len(lines)
        blank_lines = sum(1 for line in lines if not line.strip())
        comment_lines = sum(1 for line in lines if line.strip().startswith('#'))

        return {
            'stats': analyzer.stats,
            'issues': analyzer.issues,
            'blank_lines': blank_lines,
            'comment_lines': comment_lines,
            'functions': analyzer.function_names,
            'classes': analyzer.class_names,
        }

    except SyntaxError as e:
        return {
            'error': f"Syntax Error at line {e.lineno}: {e.msg}"
        }
    except Exception as e:
        return {
            'error': f"Error analyzing file: {str(e)}"
        }


def calculate_score(results):
    """Calculate code quality score"""
    if 'error' in results:
        return 0

    score = 100
    stats = results['stats']

    # Deduct points for missing docstrings
    total_definitions = stats['functions'] + stats['classes']
    if total_definitions > 0:
        docstring_percentage = (stats['docstrings'] / total_definitions) * 100
        if docstring_percentage < 50:
            score -= 20
        elif docstring_percentage < 80:
            score -= 10

    # Deduct points for issues
    score -= min(len(results['issues']) * 5, 40)

    return max(0, score)


def print_analysis(filepath, results):
    """Print analysis results"""
    print("\n" + "=" * 70)
    print(f"  Analysis Results for: {filepath}")
    print("=" * 70 + "\n")

    if 'error' in results:
        print(f"❌ {results['error']}")
        return

    stats = results['stats']

    # Print statistics
    print("📊 Code Statistics:")
    print(f"  Total Lines: {stats['lines']}")
    print(f"  Blank Lines: {results['blank_lines']}")
    print(f"  Comment Lines: {results['comment_lines']}")
    print(f"  Functions: {stats['functions']}")
    print(f"  Classes: {stats['classes']}")
    print(f"  Imports: {stats['imports']}")
    print(f"  Docstrings: {stats['docstrings']}/{stats['functions'] + stats['classes']}")

    # Print function names
    if results['functions']:
        print("\n🔧 Functions:")
        for func in results['functions']:
            print(f"  - {func}()")

    # Print class names
    if results['classes']:
        print("\n📦 Classes:")
        for cls in results['classes']:
            print(f"  - {cls}")

    # Print issues
    if results['issues']:
        print("\n⚠️  Issues Found:")
        for issue in results['issues']:
            print(f"  - {issue}")
    else:
        print("\n✅ No issues found!")

    # Calculate and print score
    score = calculate_score(results)
    print(f"\n🎯 Code Quality Score: {score}/100")

    if score >= 90:
        print("   Excellent code quality!")
    elif score >= 70:
        print("   Good code quality, minor improvements suggested")
    elif score >= 50:
        print("   Fair code quality, several improvements needed")
    else:
        print("   Code needs significant improvements")

    # Print suggestions
    print("\n💡 Suggestions:")
    if stats['docstrings'] < stats['functions'] + stats['classes']:
        print("  - Add docstrings to all functions and classes")
    if results['issues']:
        print("  - Address the naming convention issues")
        print("  - Consider refactoring complex functions")
    print("  - Keep functions small and focused")
    print("  - Follow PEP 8 style guidelines")
    print("  - Add type hints for better code clarity")


def main():
    """Main function"""
    print("\n" + "=" * 70)
    print("  Python Code Analyzer")
    print("=" * 70)

    if len(sys.argv) < 2:
        print("\nUsage: python code_analyzer.py <python_file>")
        print("\nExample:")
        print("  python code_analyzer.py my_script.py")
        sys.exit(1)

    filepath = Path(sys.argv[1])

    if not filepath.exists():
        print(f"\n❌ Error: File '{filepath}' not found")
        sys.exit(1)

    if filepath.suffix != '.py':
        print(f"\n❌ Error: '{filepath}' is not a Python file")
        sys.exit(1)

    # Analyze the file
    results = analyze_file(filepath)

    # Print results
    print_analysis(filepath, results)

    print("\n" + "=" * 70)
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nAnalysis interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ An unexpected error occurred: {e}")
        sys.exit(1)
