def required_fields_present(record, required_fields):
    return [field for field in required_fields if field not in record or record[field] in (None, "")]

def unique_values(values):
    return len(values) == len(set(values))
