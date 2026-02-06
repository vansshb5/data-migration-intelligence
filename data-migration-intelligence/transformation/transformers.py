import sqlite3
import json

SOURCE_DB = "../data/source_db/source.db"
TARGET_DB = "../data/target_db/target.db"
MAPPING_FILE = "../mapping/mapping_output.json"

def load_mappings():
    with open(MAPPING_FILE) as f:
        return json.load(f)

def fetch_source_data():
    conn = sqlite3.connect(SOURCE_DB)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    conn.close()
    return rows, columns

def apply_transformations(rows, columns, mappings):
    transformed_rows = []
    logs = []

    col_index = {col: idx for idx, col in enumerate(columns)}

    for row in rows:
        new_row = {}
        log_entry = {"source_row": row, "transformations": []}

        for m in mappings:
            src = m["source_column"]
            tgt = m["target_column"]

            if not tgt:
                continue

            # Merge fname + lname → full_name
            if tgt == "full_name":
                fname = row[col_index.get("fname")]
                lname = row[col_index.get("lname")]
                new_row[tgt] = f"{fname} {lname}"
                log_entry["transformations"].append(
                    "Merged fname and lname into full_name"
                )

            # Rename dob → birth_date
            elif src == "dob" and tgt == "birth_date":
                new_row[tgt] = row[col_index[src]]
                log_entry["transformations"].append(
                    "Renamed dob to birth_date"
                )

            # Direct mapping
            else:
                if src in col_index:
                    new_row[tgt] = row[col_index[src]]
                    log_entry["transformations"].append(
                        f"Mapped {src} to {tgt}"
                    )

        transformed_rows.append(new_row)
        logs.append(log_entry)

    return transformed_rows, logs

def insert_into_target(rows):
    conn = sqlite3.connect(TARGET_DB)
    cursor = conn.cursor()

    for r in rows:
        cursor.execute("""
            INSERT INTO customers (customer_id, full_name, email, birth_date)
            VALUES (?, ?, ?, ?)
        """, (
            r.get("customer_id"),
            r.get("full_name"),
            r.get("email"),
            r.get("birth_date")
        ))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    mappings = load_mappings()
    rows, columns = fetch_source_data()
    transformed_rows, logs = apply_transformations(rows, columns, mappings)

    insert_into_target(transformed_rows)

    with open("transformation_log.json", "w") as f:
        json.dump(logs, f, indent=4)

    print("✅ STEP 3 complete: Data transformed and loaded into target")
