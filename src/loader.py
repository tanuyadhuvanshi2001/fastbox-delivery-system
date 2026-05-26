import json
import os


def load_data(filepath: str) -> dict:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Input file not found at: '{filepath}'")

    try:
        with open(filepath, "r") as file:
            data = json.load(file)
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"Invalid JSON format in '{filepath}': {e.msg}", e.doc, e.pos)

    required_keys = ["warehouses", "agents", "packages"]
    for key in required_keys:
        if key not in data:
            raise ValueError(f"Missing required key '{key}' in input JSON.")

    required_package_fields = ["id", "warehouse", "destination"]
    for i, package in enumerate(data["packages"]):
        for field in required_package_fields:
            if field not in package:
                raise ValueError(f"Package at index {i} is missing field '{field}'.")
        if package["warehouse"] not in data["warehouses"]:
            raise ValueError(f"Package '{package['id']}' references unknown warehouse '{package['warehouse']}'.")

    print(f"✅ Data loaded successfully from '{filepath}'")
    print(f"   → {len(data['warehouses'])} warehouses, {len(data['agents'])} agents, {len(data['packages'])} packages\n")

    return data
