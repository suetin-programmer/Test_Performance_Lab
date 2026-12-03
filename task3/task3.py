import json
import sys
from typing import Any
from jsonpath_ng import parse

def load_json(path: str )-> dict[Any, Any]:
    with open(path, encoding = "utf-8" ) as file:
        return json.load(file)

def write_json(path: str, data: dict[Any, Any]) -> None:
    with open(path, "w", encoding = "utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent = 2)

def get_res_id(data: dict[str, Any])-> dict[int, Any]:
    return {i.get("id"): i.get('value') for i in data.get('values')}

def fill_test(tests: dict[str, Any], values: dict[int, Any])-> None:
    for i in parse("$..value").find(tests):
        parent = i.context.value

        if not isinstance(parent, dict):
            continue

        test_id = parent.get("id")

        if test_id is None:
            continue

        if test_id in values:
            parent["value"] = values[test_id]

def main()-> None:
    args = sys.argv[1:]

    if args:
        path_values, path_tests, path_result = args
    else:
        path_values, path_tests, path_result = input().split()

    values = get_res_id(load_json(path_values))
    tests = load_json(path_tests)

    fill_test(tests, values)

    write_json(path_result, tests)

if __name__ == "__main__":
    main()