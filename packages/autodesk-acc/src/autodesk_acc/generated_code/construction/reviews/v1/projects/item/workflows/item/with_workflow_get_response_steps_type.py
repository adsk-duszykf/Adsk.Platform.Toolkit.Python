from enum import Enum

class WithWorkflowGetResponse_steps_type(str, Enum):
    INITIATOR = "INITIATOR",
    REVIEWER = "REVIEWER",
    APPROVER = "APPROVER",

