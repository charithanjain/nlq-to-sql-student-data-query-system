# Student Data Query Project

## Overview

The **Student Data Query Project** allows users to ask natural language questions about a database and get SQL query results instantly. The system converts user questions into SQL queries using AI and returns the results from a MySQL database.

Example:

- User Question: `Show all students in CSE`
- Generated SQL: `SELECT * FROM admission_register WHERE branch LIKE '%CSE%';`

---

## Features

- Convert natural language questions to SQL queries.
- Execute only safe SELECT queries.
- Display results dynamically on the frontend.
- CRUD interface for managing student data.
- AI-powered SQL generation using GROQ API (Llama-3.1).

---

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Database:** MySQL
- **AI / NLP:** GROQ API (Llama-3.1)
- **HTTP Requests:** Python `requests` library
- **Security:** SQL validation to allow only SELECT queries

---

## Database

**Table:** `admission_register`

| Column Name  | Type    | Description               |
| ------------ | ------- | ------------------------- |
| id           | INT     | Unique student ID         |
| student_name | VARCHAR | Student full name         |
| usn          | VARCHAR | University Student Number |
| branch       | VARCHAR | Branch of study           |
| year         | INT     | Year of study             |
| section      | VARCHAR | Section of student        |
| phone        | VARCHAR | Contact number            |
| address      | VARCHAR | Student address           |

---

## Installation

1. **Clone the repository:**

```bash
git clone <repository_url>
cd nlq-to-mysql
```

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

3. **Configure API Key:**

```bash
   Create config.py and add:
   GROQ_API_KEY = "your_groq_api_key_here"
```

4. **Set up MySQL database:**

```bash
   Create database railway and table admission_register.
   Add sample student data.
```
