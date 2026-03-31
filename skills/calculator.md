---
name: calculator
description: Safely evaluates a math expression and returns the result
parameters:
  - name: expression
    type: string
    description: A math expression like "42 * 7"
    required: true
---

## Overview

This skill evaluates mathematical expressions safely. It uses Python's AST (Abstract Syntax Tree) to parse and evaluate expressions, which prevents arbitrary code execution.

## Usage

Provide a mathematical expression as a string. The calculator will:
1. Parse the expression safely using `ast.parse()`
2. Evaluate it
3. Return the numeric result

## Examples

- `calculator("2 + 2")` → `"4"`
- `calculator("10 * 5")` → `"50"`
- `calculator("100 / 4")` → `"25.0"`
- `calculator("2 ** 8")` → `"256"`

## How It Works

This skill uses Python's `ast` module to safely parse and evaluate mathematical expressions. It:
1. Parses the expression into an Abstract Syntax Tree
2. Evaluates the AST safely (no arbitrary code execution)
3. Returns the result as a string
4. Catches and reports any evaluation errors

## Notes

- Supports basic arithmetic: `+`, `-`, `*`, `/`, `**` (power), `%` (modulo)
- Handles parentheses for grouping: `(2 + 3) * 4`
- Returns errors gracefully if the expression is invalid
