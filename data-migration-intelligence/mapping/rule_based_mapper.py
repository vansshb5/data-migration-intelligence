def rule_based_match(source_col, target_cols):
    """
    Simple deterministic rules for column matching
    """
    source = source_col.lower().replace("_", "")

    for tgt in target_cols:
        target = tgt.lower().replace("_", "")

        # Exact match
        if source == target:
            return tgt, 0.95, "Exact name match"

        # Common enterprise synonyms
        synonyms = {
            "userid": ["customerid", "custid"],
            "dob": ["birthdate"],
            "email": ["email"],
        }

        for key, values in synonyms.items():
            if source == key and target in values:
                return tgt, 0.9, "Enterprise synonym match"

    return None, 0, None
