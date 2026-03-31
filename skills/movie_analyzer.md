---
name: movie_analyzer
description: Analyzes IMDb Top 250 movies dataset to extract insights about movies, genres, ratings, budgets, and popularity
parameters:
  - name: query
    type: string
    description: Natural language analytical question (e.g., "What are the top genres?", "Show me the best movies", "How many movies are there?")
    required: true
---

## Overview

This skill enables you to ask natural language questions about the IMDb Top 250 movies dataset. You don't need to write code or know the exact column names - just ask questions in plain English.

## When to Use This Skill

Use this skill when the user wants to:
- Get statistics about the movie dataset (counts, averages, distributions)
- Find top-rated, most popular, or highest-grossing movies
- Understand genre patterns and distributions
- Compare movies by different metrics
- Explore the dataset structure and available information

## How to Formulate Queries

The skill understands natural language questions like:

**Count Questions:**
- "How many movies are in the dataset?"
- "What's the total number of movies?"

**Genre Analysis:**
- "What are the most common genres?"
- "Show me the top 5 genres by movie count"
- "Which genre appears most frequently?"

**Ranking Questions:**
- "What are the top 10 movies by rating?"
- "Show me the most popular movies"
- "Which movies have the most votes?"

**Statistics:**
- "What's the average budget?"
- "Show me budget statistics"
- "What's the average runtime?"

**Exploration:**
- "Tell me about this dataset"
- "What information is available?"

## Examples

Good queries:
- "How many movies are there?"
- "What are the top 3 genres?"
- "Show me the 5 most popular movies"
- "What's the average movie budget?"
- "Tell me about the dataset"

Avoid:
- Specific director names (unless in dataset columns)
- Year-based filtering (not in schema)
- Complex multi-step analysis (use multiple skill calls instead)

## Response Format

The skill returns human-readable text with:
- Direct answers to your question
- Formatted lists for rankings
- Statistical summaries with proper formatting
- Error messages if the dataset is unavailable

## Implementation Instructions for the Agent

When you receive a query, follow these steps:

1. **Identify the query type** from the examples above
2. **Extract the relevant data** from the dataset context:
   - Use `total_movies` for count queries
   - Use `sample_data` to understand data structure
   - Use `numeric_columns` for statistical queries
   - Use `categorical_columns` for genre/rating queries
3. **Perform the analysis** based on the query intent
4. **Format your response** clearly with the results

### Analysis Patterns

**For counts:** Report the total number directly
**For genres:** Parse the comma-separated genres, count occurrences, rank them
**For rankings:** Sort by the relevant metric (votes, budget, etc.)
**For statistics:** Calculate mean, median, min, max as appropriate
**For exploration:** Provide an overview of dataset structure and capabilities

## Notes for the Agent

- This skill is READ-ONLY (doesn't modify data)
- Automatically handles missing values in budget column
- Genres are comma-separated (movies can have multiple genres)
- `num_votes` is a proxy for popularity
- If unsure what to ask, start with "Tell me about the dataset"

## 🧠 Reasoning Patterns

- Treat `num_votes` as a proxy for popularity
- Handle missing budgets carefully (ignore or impute)
- Split `genres` into lists before analysis
- Use aggregation and grouping for insights

---

## 🛠️ Example Queries

- "Top 10 most popular movies"
- "Most common genres in the dataset"
- "Average runtime of drama movies"
- "Movies with highest budget but low votes"
- "Distribution of content ratings"
- "Find movies under 100 minutes with high popularity"

---

## ⚙️ Implementation Notes

- Use pandas for data manipulation
- Normalize genres using `.split(',')`
- Use groupby + aggregation for summaries
- Sort by `num_votes` for ranking
- Handle missing values using:
  - Drop (`dropna`)
  - Fill (`fillna`) depending on use-case

---

## 🚫 Limitations

- No direct rating field (uses votes as proxy)
- Budget data may be incomplete
- Genre field requires preprocessing

---

## ✅ Output Format

- Tables for structured results
- Bullet points for insights
- Optional charts (if visualization enabled)

---

## 🚀 Extensions

- Add IMDb rating if available
- Time-series analysis (if release year added)
- Recommendation system based on genres
- Clustering movies by features

---