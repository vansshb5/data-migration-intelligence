import sqlite3
import json

SOURCE_DB = "../data/source_db/source.db"
TARGET_DB = "../data/target_db/target.db"

def get_row_count(db_path, table):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_null_counts(db_path, table, columns):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    nulls = {}

    for col in columns:
        cursor.execute(f"SELECT COUNT(*) FROM {table} WHERE {col} IS NULL")
        nulls[col] = cursor.fetchone()[0]

    conn.close()
    return nulls

def get_duplicate_count(db_path, table, pk):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT COUNT(*) FROM (
            SELECT {pk}, COUNT(*) 
            FROM {table}
            GROUP BY {pk}
            HAVING COUNT(*) > 1
        )
    """)
    dupes = cursor.fetchone()[0]
    conn.close()
    return dupes

if __name__ == "__main__":

    report = {}

    # 1️⃣ Row count validation
    source_rows = get_row_count(SOURCE_DB, "users")
    target_rows = get_row_count(TARGET_DB, "customers")

    report["row_count"] = {
        "source": source_rows,
        "target": target_rows,
        "match": source_rows == target_rows
    }

    # 2️⃣ NULL validation
    target_columns = ["customer_id", "full_name", "email", "birth_date"]
    report["null_counts"] = get_null_counts(
        TARGET_DB, "customers", target_columns
    )

    # 3️⃣ Duplicate PK check
    report["duplicate_primary_keys"] = get_duplicate_count(
        TARGET_DB, "customers", "customer_id"
    )

    # 4️⃣ Overall status
    report["status"] = "PASS" if (
        report["row_count"]["match"] and
        report["duplicate_primary_keys"] == 0
    ) else "FAIL"

    with open("validation_report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("✅ STEP 4 complete: Validation report generated")
