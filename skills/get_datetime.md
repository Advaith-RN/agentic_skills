---
name: get_datetime
description: Returns the current date and time
parameters: []
---

## Overview

This skill returns the current date and time in a human-readable format. No parameters are required.

## Usage

Call this skill whenever you need to know the current date and time. It returns the time in standard format: `YYYY-MM-DD HH:MM:SS`

## Examples

- `get_datetime()` → `"2026-03-31 14:32:15"`

Useful for:
- Timestamping log entries
- Recording when tasks were completed
- Comparing with file timestamps

## How It Works

This skill retrieves the current system date and time. It:
1. Accesses the system clock
2. Formats the datetime in a standard human-readable format
3. Returns the formatted string

## Notes

- Format: `YYYY-MM-DD HH:MM:SS` (e.g., `2026-03-31 14:32:15`)
- Uses 24-hour time format
- No parameters required
- Useful for timestamps, logging, and time-based operations
