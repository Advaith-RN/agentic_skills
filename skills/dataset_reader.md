---
name: dataset_reader
description: Discovers and reads files from the dataset folder, automatically determining which file to read based on the user's query
parameters:
  - name: query
    type: string
    description: Natural language request about dataset files (e.g., "list available files", "read the movie data", "what datasets exist?")
    required: true
---

## Overview

This skill is your gateway to exploring available dataset files. Use it when you need to:
- Discover what data files exist in the workspace
- Read and understand the structure of a dataset
- Get a preview of file contents before deeper analysis

## When to Use This Skill

Use this skill when:
- You don't know what files are available in the `dataset/` folder
- You need to read a specific file's contents
- You want a quick preview of a dataset's structure
- The user asks "what data do you have access to?"
- You need to identify which file contains specific information

**DO NOT use this skill for:**
- Statistical analysis (use `movie_analyzer` instead)
- Complex queries about data content
- Filtering, aggregating, or transforming data

## How to Formulate Queries

The skill understands natural language requests:

**Discovery Queries:**
- "List all files in the dataset folder"
- "What files are available?"
- "Show me what datasets exist"
- "What data can you access?"

**Reading Specific Files:**
- "Read the IMDB movies dataset"
- "Show me the contents of imdb_top_250_movies_clean.csv"
- "Read the movie data file"

**General Exploration:**
- "What's in the dataset folder?"
- "Read the first dataset you find"

## Examples

✅ Good queries:
- "List all available files"
- "Read the movie dataset"
- "What files are in the dataset folder?"
- "Show me the IMDB data"

❌ Avoid:
- "How many movies are there?" → Use `movie_analyzer` instead
- "What are the top genres?" → Use `movie_analyzer` instead
- Complex analysis questions → Use `movie_analyzer` instead

## Response Format

**For file listing requests:**
```
Available dataset files:
  - filename.csv (size bytes)
  - another_file.txt (size bytes)
```

**For CSV files:**
```
[FILE] filename.csv
Rows: X,XXX | Columns: X

Schema: column1, column2, column3...

Preview (first 3 rows):
[formatted table preview]
```

**For text files:**
```
[FILE] filename.txt
Size: X,XXX chars

[First 500 characters of content]
```

## Typical Workflow

1. **First**: Call `dataset_reader("List all files")` to discover available files
2. **Then**: Call `dataset_reader("Read [specific file]")` to examine structure
3. **Finally**: Call `movie_analyzer("...")` for statistical analysis

## Notes for the Agent

- Always start with file discovery if you're unsure what's available
- CSV files get structured previews with pandas
- Text files show first 500 characters
- Automatically selects the most relevant file based on query keywords
- Falls back to first CSV file if no match found
- Returns clear error messages if dataset folder is missing

## Related Skills

- `movie_analyzer`: For statistical analysis and complex queries about movie data
- `read_file`: For reading arbitrary files outside the dataset folder
