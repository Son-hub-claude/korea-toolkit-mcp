# packages: pydantic
# task: validate user data with models
from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator


class Address(BaseModel):
    city: str
    zip_code: str = Field(pattern=r"^\d{5}$")


class User(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    id: int
    name: str = Field(min_length=1)
    signup: date
    end: Optional[date] = None
    addresses: list[Address] = []

    @field_validator("name")
    @classmethod
    def title_case(cls, v: str) -> str:
        return v.title()

    @model_validator(mode="after")
    def check_dates(self):
        if self.end and self.end < self.signup:
            raise ValueError("end before signup")
        return self


user = User.model_validate(
    {"id": "1", "name": "  ada lovelace ", "signup": "2024-01-05",
     "addresses": [{"city": "London", "zip_code": "12345"}]}
)
print(user.model_dump_json(indent=2))

try:
    User(id="x", name="", signup="nope")
except ValidationError as e:
    for err in e.errors():
        print(err["loc"], err["msg"])
print(sorted(User.model_json_schema()["properties"]))
