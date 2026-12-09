from typing import Any


def parsing(filename: str) -> dict[str, Any]:
    '''Parses a configuration file to extract maze generation parameters'''
    result: dict[str, Any] = {}
    int_keys = ["WIDTH", "HEIGHT", "SEED"]
    coor_keys = ["ENTRY", "EXIT"]
    bool_keys = ["PERFECT"]
    try:
        with open(filename) as file:
            for line in file:
                clean_line = line.strip()
                if not clean_line or clean_line.startswith("#"):
                    continue
                if "=" in clean_line:
                    key, value = clean_line.split("=", 1)
                    if key in int_keys:
                        result[key] = int(value)
                    elif key in coor_keys:
                        x, y = value.split(",")
                        result[key] = (int(x), int(y))
                    elif key in bool_keys:
                        value = value.lower()
                        if value == "true":
                            result[key] = True
                        elif value == "false":
                            result[key] = False
                        else:
                            raise ValueError("Expected 'true' or 'false'")
                    else:
                        result[key] = value
    except Exception as e:
        print(e)
    return result
