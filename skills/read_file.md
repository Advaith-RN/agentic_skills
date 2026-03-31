---
name: read_file
description: Reads and returns the contents of a file at the given path
parameters:
  - name: path
    type: string
    description: Relative or absolute path to the file
    required: true
---

## Overview

This skill reads the complete contents of a file from the file system. It works with both relative and absolute paths.

## Usage

Provide the path to a file you want to read. The skill will:
1. Open the file in read mode
2. Return the full file contents as a string
3. Handle errors gracefully if the file doesn't exist

## Examples

- `read_file("test.txt")` → reads contents of test.txt
- `read_file("data/input.csv")` → reads from nested directory
- `read_file("/absolute/path/file.txt")` → reads from absolute path

## How It Works

This skill opens and reads files from the file system. It:
1. Accepts a file path (relative or absolute)
2. Opens the file in text read mode
3. Returns the complete file contents as a string
4. Handles file-not-found errors gracefully

## Notes

- Works with any text-based file format (.txt, .md, .csv, .json, etc.)
- Relative paths are resolved from the current working directory
- Returns a clear error message if the file doesn't exist
- Reads the entire file at once (not suitable for very large files)
