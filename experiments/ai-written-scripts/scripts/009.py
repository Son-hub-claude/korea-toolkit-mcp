# packages: attrs
# task: define data classes with validation
import attr
from attrs import asdict, define, evolve, field, frozen, validators


@frozen
class Point:
    x: float = field(converter=float)
    y: float = field(converter=float)


@define
class Employee:
    name: str = field(validator=[validators.instance_of(str), validators.min_len(1)])
    salary: int = field(validator=validators.gt(0))
    tags: list[str] = field(factory=list)
    location: Point = field(default=Point(0, 0))

    @property
    def monthly(self) -> float:
        return self.salary / 12


emp = Employee("Grace", 120000, ["eng"], Point("1.5", 2))
print(emp)
print(emp.monthly)
print(asdict(emp))

promoted = evolve(emp, salary=140000)
print(promoted.salary, promoted == emp)

try:
    Employee("", -5)
except ValueError as e:
    print("invalid:", e)

try:
    emp.location.x = 5
except attr.exceptions.FrozenInstanceError:
    print("Point is immutable")
