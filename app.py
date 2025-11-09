from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
import google.generativeai as genai

# ✅ Configure API Key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ✅ Function to generate SQL Query using Gemini
def get_gemini_response(question):
    model = genai.GenerativeModel("gemini-flash-latest")

    prompt = f"""
    Convert this natural language question into an SQL query for SQLite.

    Table name: STUDENT
    Columns:
        NAME TEXT,
        CLASS TEXT,
        SECTION TEXT,
        MARKS INTEGER

    Rules:
    - Return ONLY the SQL query.
    - No explanation.
    - No markdown.
    - Use correct column names.
    - Always include WHERE clause if user asks for any student's detail.

    User question: "{question}"
    """

    response = model.generate_content(prompt)
    return response.text.strip()

# ✅ Function to run SQL
def read_sql_query(sql, db):
    try:
        conn = sqlite3.connect(db)
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        conn.close()
        return rows
    except Exception as e:
        return [("SQL ERROR:", str(e))]

# ✅ Streamlit UI
st.set_page_config(page_title="Gemini SQL Query Bot")
st.header("Gemini App to Retrieve SQL Data")

question = st.text_input("Input:")

if st.button("Ask the question"):
    sql_query = get_gemini_response(question)

    st.subheader("✅ Generated SQL Query:")
    st.code(sql_query)

    data = read_sql_query(sql_query, "student.db")

    st.subheader("✅ SQL Result:")
    for row in data:
        st.write(row)
