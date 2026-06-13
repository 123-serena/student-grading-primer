# Edge Case: Invalid Mark Range on Create/Update

## Edge Case Identified

The spec states that `mark` is accepted as an integer for `POST /students` and `PUT /students/{id}`, but does not define what constitutes a valid mark value. A client could submit a mark of `-50` or `999`, which are nonsensical for an academic grading system (marks are typically 0–100).

## How It Is Handled

In both `POST /students` and `PUT /students/{id}`, the backend validates that `mark`:

- Is an integer (not a float or string)
- Falls within the inclusive range **0 to 100**

If the validation fails, the API returns a `404` response with an error message:

```json
{ "error": "mark must be an integer between 0 and 100" }
```

## Why This Choice

A mark outside 0–100 has no meaningful interpretation in a student grading context and would corrupt statistics (average, min, max). Rejecting it at the API boundary prevents bad data from ever reaching the database, keeping the dataset consistent without needing extra cleanup logic.
