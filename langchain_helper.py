# langchain_helper.py
import os
from dotenv import load_dotenv
load_dotenv()
import re
import pandas as pd
from sqlalchemy import text
from langchain.chains import create_sql_query_chain
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase

# 🔹 Setup LLM (Gemini)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    api_key=os.environ["GOOGLE_API_KEY"],
    stop=["\nSQLResult:", "\nAnswer:", "\nQuestion:"]
)

# 🔹 Connect to your MySQL database
db_user = "root"
db_password = "#sample_password"
db_host = "localhost"
db_name = "autos"

db = SQLDatabase.from_uri(f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}")

# 🔹 Helper to clean the LLM output
def clean_sql(text: str) -> str:
    t = text.strip()
    t = re.sub(r"^```(?:sql)?\s*|\s*```$", "", t, flags=re.I|re.M)
    t = t.replace("SQLQuery:", "")
    t = t.split("SQLResult:")[0].split("Answer:")[0].split("Question:")[0]
    m = re.search(r"(?is)\bselect\b.*", t)
    return m.group(0).strip().rstrip(";") if m else t

# 🔹 Main function
def ask_sql(question: str):
    """
    Given a natural language question, generate SQL, execute it,
    and return (sql_query, pandas.DataFrame result).
    """
    sql_chain = create_sql_query_chain(llm, db)
    raw = sql_chain.invoke({"question": question})
    sql = clean_sql(raw)

    try:
        with db._engine.connect() as conn:
            result = conn.execute(text(sql))
            df = pd.DataFrame(result.fetchall(), columns=result.keys())
        return sql, df
    except Exception as e:
        return sql, pd.DataFrame({"Error": [str(e)]})
