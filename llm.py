import requests
from config import GROQ_API_KEY

def nl_to_sql(question):
    url = "https://api.groq.com/openai/v1/chat/completions"

    prompt = f"""
You are an expert MySQL query generator.

Database: railway
Table: admission_register

Columns:
id, student_name, usn, branch, year, section, phone, address

STRICT RULES:
- Only generate valid MySQL SELECT queries
- Do NOT include explanation
- Do NOT include ``` or text formatting
- Use LIKE for text fields (student_name, branch, usn, section)
- Use exact column values from the table
- Branch column values in the table are abbreviations: CSE, ECE, EEE, ME, CV, ISE
- If the user types a full branch name, convert it to the abbreviation in SQL:
    Computer Science -> CSE
    Electronics -> ECE
    Electrical -> EEE
    Mechanical -> ME
    Civil -> CV
    Information Science -> ISE
- You are allowed to use aggregation functions like COUNT(), SUM(), AVG() if user asks
- Output ONLY the SQL query

Examples:
Q: Show all students
SQL: SELECT * FROM admission_register;

Q: Get students in CSE
SQL: SELECT * FROM admission_register WHERE branch LIKE '%CSE%';

Q: Get details of Charitha
SQL: SELECT * FROM admission_register WHERE student_name LIKE '%Charitha%';

Q: Count of Electrical students
SQL: SELECT COUNT(*) AS total FROM admission_register WHERE branch LIKE '%EEE%';

Q: Get details of Charitha
SQL: SELECT * FROM admission_register WHERE student_name LIKE '%Charitha%';

User Question: {question}
"""

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": "You generate only SQL queries."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0   
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        data = response.json()

        print("GROQ RESPONSE:", data) 

        if 'choices' not in data:
            return f"ERROR: {data}"

        sql = data['choices'][0]['message']['content'].strip()

        sql = sql.replace("```sql", "").replace("```", "").strip()

        return sql

    except Exception as e:
        return f"ERROR: {str(e)}"