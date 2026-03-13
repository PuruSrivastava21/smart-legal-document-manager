# smart-legal-document-manager

A Django-based system that helps lawyers manage legal documents with version history and change tracking.  
The system ensures documents are never overwritten and allows users to compare changes between versions.

---

## Features

- Create legal documents with a title and content
- Every update creates a **new version** instead of overwriting the previous one
- View complete **version history** of each document
- **Compare two versions** to see what changed
- Delete individual versions or entire documents
- Smart notification when a significant change is made

---

## User Guide

1. Open the dashboard:
```
http://127.0.0.1:8000/
```

2. Create a document using **Create Document**.

3. Open a document from the list to view its **version history**.

4. Click **Edit** to modify the document.  
   This creates a **new version** instead of overwriting the old one.

5. Use the **Compare** button to compare two versions and see the differences.

---

## Comparison Logic

The system uses Python's `difflib` library to compare two versions of a document.

`difflib.ndiff()` performs a **line-by-line comparison** between the texts.

Output symbols:
- `+` → Added line
- `-` → Removed line
- ` ` → Unchanged line

Example:

```
- The tenant must pay rent before the 5th
+ The tenant must pay rent before the 3rd
```

This allows users to clearly identify what changed between versions.

---

## Technologies Used

- Python
- Django
- SQLite
- HTML/CSS
- Python `difflib` for text comparison
