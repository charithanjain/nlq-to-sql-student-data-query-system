from flask import Flask, render_template, request, jsonify
from db import execute_query
from llm import nl_to_sql

app = Flask(__name__)

# ✅ COLUMN LIST (USED FOR SQL ONLY)
COLUMNS = [
    "id",
    "student_name",
    "usn",
    "branch",
    "year",
    "section",
    "phone",
    "address"
]

# ---------------- DASHBOARD ----------------
@app.route('/')
def dashboard():
    return render_template("dashboard.html")


# ---------------- CRUD PAGE ----------------
@app.route('/crud')
def crud_page():
    return render_template("crud.html")


# ---------------- NLQ PAGE ----------------
@app.route('/nlq')
def nlq_page():
    return render_template("nlq.html")


# ---------------- CREATE ----------------
@app.route('/add', methods=['POST'])
def add():
    data = request.json

    query = """
    INSERT INTO admission_register 
    (student_name, usn, branch, year, section, phone, address)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        data['student_name'],
        data['usn'],
        data['branch'],
        data['year'],
        data['section'],
        data['phone'],
        data['address'],
    )

    return jsonify(execute_query(query, values))


# ---------------- READ ----------------
@app.route('/students')
def get_students():
    query = f"SELECT {', '.join(COLUMNS)} FROM admission_register"
    result = execute_query(query)

    # ✅ NO REORDERING NEEDED (frontend handles it)
    return jsonify(result)


# ---------------- UPDATE ----------------
@app.route('/update/<int:id>', methods=['PUT'])
def update(id):
    data = request.json

    query = """
    UPDATE admission_register 
    SET 
        student_name=%s,
        usn=%s,
        branch=%s,
        year=%s,
        section=%s,
        phone=%s,
        address=%s
    WHERE id=%s
    """

    values = (
        data['student_name'],
        data['usn'],
        data['branch'],
        data['year'],
        data['section'],
        data['phone'],
        data['address'],
        id
    )

    return jsonify(execute_query(query, values))


# ---------------- DELETE ----------------
@app.route('/delete/<int:id>', methods=['DELETE'])
def delete(id):
    return jsonify(
        execute_query("DELETE FROM admission_register WHERE id=%s", (id,))
    )


# ---------------- NLQ ----------------
@app.route('/ask', methods=['POST'])
def ask():
    question = request.json['question']

    sql = nl_to_sql(question)

    # 🔥 CLEAN SQL OUTPUT
    sql = sql.strip()
    sql = sql.replace("```sql", "").replace("```", "").strip()

    if sql.lower().startswith("sql:"):
        sql = sql[4:].strip()

    if "select" in sql.lower():
        sql = sql[sql.lower().find("select"):]

    if not sql.lower().startswith("select"):
        return jsonify({
            "error": "Only SELECT queries allowed",
            "raw_output": sql
        })

    result = execute_query(sql)

    return jsonify({
        "generated_sql": sql,
        "result": result
    })


# ---------------- RUN ----------------
if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)