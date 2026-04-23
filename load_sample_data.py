import pymysql
import json

def lambda_handler(event, context):
    conn = pymysql.connect(
        host="grc-capstone-db.c07ec48kmxmg.us-east-1.rds.amazonaws.com",
        user="grcadmin",
        password="SecurePass123",
        database="grcdb"
    )
    cursor = conn.cursor()
    with open("sample_data.sql", "r") as f:
        sql = f.read()
    count = 0
    for statement in sql.split(";"):
        if statement.strip():
            try:
                cursor.execute(statement)
                count += 1
            except Exception as e:
                print(f"Skipping: {e}")
    conn.commit()
    conn.close()
    return {"statusCode": 200, "body": f"Loaded {count} statements"}
