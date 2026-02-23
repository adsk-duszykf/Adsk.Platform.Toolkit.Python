from enum import Enum

class WorkflowsPostResponse_steps_type(str, Enum):
    INITIATOR = "INITIATOR",
    REVIEWER = "REVIEWER",
    APPROVER = "APPROVER",

