# packages: marshmallow
# task: serialize and validate objects with schemas
from dataclasses import dataclass
from datetime import date

from marshmallow import Schema, ValidationError, fields, post_load, validate, validates, validates_schema


@dataclass
class Booking:
    guest: str
    start: date
    end: date
    rooms: int = 1


class BookingSchema(Schema):
    guest = fields.String(required=True, validate=validate.Length(min=2))
    start = fields.Date(required=True)
    end = fields.Date(required=True)
    rooms = fields.Integer(load_default=1, validate=validate.Range(min=1, max=5))
    nights = fields.Method("get_nights", dump_only=True)

    def get_nights(self, obj):
        return (obj.end - obj.start).days

    @validates("guest")
    def no_digits(self, value, **kwargs):
        if any(c.isdigit() for c in value):
            raise ValidationError("no digits allowed")

    @validates_schema
    def check_order(self, data, **kwargs):
        if data["end"] <= data["start"]:
            raise ValidationError("end must be after start", "end")

    @post_load
    def make(self, data, **kwargs):
        return Booking(**data)


schema = BookingSchema()
booking = schema.load({"guest": "Ann", "start": "2024-05-01", "end": "2024-05-04"})
print(booking)
print(schema.dump(booking))
print(BookingSchema(many=True, only=("guest", "nights")).dumps([booking, booking]))

try:
    schema.load({"guest": "R2D2", "start": "2024-05-05", "end": "2024-05-01", "rooms": 9})
except ValidationError as err:
    print(err.messages)
