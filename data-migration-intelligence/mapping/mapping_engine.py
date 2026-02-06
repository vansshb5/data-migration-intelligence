import json
from rule_based_mapper import rule_based_match
from semantic_mapper import semantic_match

# Load schemas
with open("../schema/source_schema.json") as f:
    source_schema = json.load(f)

with open("../schema/target_schema.json") as f:
    target_schema = json.load(f)

source_columns = []
target_columns = []

for table in source_schema["tables"]:
    for col in table["columns"]:
        source_columns.append(col["name"])

for table in target_schema["tables"]:
    for col in table["columns"]:
        target_columns.append(col["name"])

mappings = []

for src in source_columns:
    # Step 1: Rule-based
    tgt, score, reason = rule_based_match(src, target_columns)

    # Step 2: Semantic (fallback)
    if not tgt:
        tgt, score, reason = semantic_match(src, target_columns)

    if tgt:
        mappings.append({
            "source_column": src,
            "target_column": tgt,
            "confidence": score,
            "reason": reason
        })
    else:
        mappings.append({
            "source_column": src,
            "target_column": None,
            "confidence": 0,
            "reason": "No suitable match found"
        })

# Save mapping output
with open("mapping_output.json", "w") as f:
    json.dump(mappings, f, indent=4)

print("✅ Column mapping completed → mapping_output.json")
