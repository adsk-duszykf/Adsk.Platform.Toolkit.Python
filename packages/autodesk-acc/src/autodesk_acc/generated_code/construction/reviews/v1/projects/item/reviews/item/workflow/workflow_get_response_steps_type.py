from enum import Enum

class WorkflowGetResponse_steps_type(str, Enum):
    INITIATOR = "INITIATOR",
    REVIEWER = "REVIEWER",
    APPROVER = "APPROVER",

