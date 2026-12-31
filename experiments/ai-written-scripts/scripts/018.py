# packages: jsonschema
# task: validate JSON documents against a schema
from jsonschema import Draft202012Validator, FormatChecker, ValidationError, validate

schema = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$defs": {"tag": {"type": "string", "minLength": 2}},
    "type": "object",
    "properties": {
        "id": {"type": "integer", "minimum": 1},
        "email": {"type": "string", "format": "email"},
        "tags": {"type": "array", "items": {"$ref": "#/$defs/tag"}, "uniqueItems": True},
        "role": {"enum": ["admin", "user"]},
    },
    "required": ["id", "email"],
    "additionalProperties": False,
}

Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema, format_checker=FormatChecker())

documents = [
    {"id": 1, "email": "a@b.com", "tags": ["ok"], "role": "admin"},
    {"id": 0, "email": "nope", "tags": ["x", "x"], "extra": 1},
]

for i, doc in enumerate(documents):
    errors = sorted(validator.iter_errors(doc), key=lambda e: list(map(str, e.path)))
    if not errors:
        print(f"document {i}: valid")
    for err in errors:
        path = ".".join(map(str, err.path)) or "<root>"
        print(f"document {i}: {path}: {err.message}")

try:
    validate(instance={"email": "a@b.com"}, schema=schema)
except ValidationError as e:
    print("validate():", e.message)
