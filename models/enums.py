from enum import Enum

class EventTagEnum(Enum):
    hackathon = "hackathon"
    ctf = "ctf"
    workshop = "workshop"

class PositionEnum(Enum):
    member = "member"
    lead = "lead"
    co_lead = "co_lead"
