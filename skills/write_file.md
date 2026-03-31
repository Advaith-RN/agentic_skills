---
name: write_file
description: Writes content to a file at the given path
parameters:
  - name: path
    type: string
    description: Path to write the file to
    required: true
  - name: content
    type: string
    description: The content to write
    required: true
---

## Overview

This skill writes content to a file at the specified path. If the file doesn't exist, it creates it. If it does exist, it overwrites the contents.

## Usage

Provide both the file path and the content to write. The skill will:
1. Create or overwrite the target file
2. Write the provided content
3. Return a success message

## Examples

- `write_file("output.txt", "Hello World")` → creates/overwrites output.txt
- `write_file("result.md", "# Report\n\nData...")` → writes markdown content
- `write_file("data.json", '{"key": "value"}')` → writes JSON data

## How It Works

This skill creates or overwrites files on the file system. It:
1. Accepts a target file path and content string
2. Opens the file in write mode (creates if doesn't exist)
3. Writes the provided content
4. Returns a confirmation message

## Notes

- Creates the file if it doesn't exist
- Overwrites existing files completely
- Works with any text-based file format
- Relative paths are resolved from the current working directory
- Returns a success message with the file path upon completion
