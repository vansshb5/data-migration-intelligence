import json
from sqlalchemy import create_engine, inspect
import os
def extract_schema(db_path, output_file, db_label):
    """
    Extracts schema details from a database and saves as JSON
    """
    db_path = os.path.abspath(db_path)
    engine = create_engine(f"sqlite:///{db_path}")
    inspector = inspect(engine)

    schema_info = {
        "database": db_label,
        "tables": []
    }

    for table_name in inspector.get_table_names():
        columns_info = []

        for column in inspector.get_columns(table_name):
            columns_info.append({
                "name": column["name"],
                "type": str(column["type"]),
                "nullable": column["nullable"],
                "primary_key": column.get("primary_key", False)
            })

        schema_info["tables"].append({
            "table_name": table_name,
            "columns": columns_info
        })

    with open(output_file, "w") as f:
        json.dump(schema_info, f, indent=4)

    print(f"✅ Schema extracted for {db_label} → {output_file}")


if __name__ == "__main__":
    # SOURCE DATABASE
    extract_schema(
        db_path="../data/source_db/source.db",
        output_file="source_schema.json",
        db_label="source"
    )

    # TARGET DATABASE
    extract_schema(
        db_path="../data/target_db/target.db",
        output_file="target_schema.json",
        db_label="target"
    )
