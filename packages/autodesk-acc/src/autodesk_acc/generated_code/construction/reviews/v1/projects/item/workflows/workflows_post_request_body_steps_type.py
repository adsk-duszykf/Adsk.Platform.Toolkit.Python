from enum import Enum

class WorkflowsPostRequestBody_steps_type(str, Enum):
    INITIATOR = "INITIATOR",
    REVIEWER = "REVIEWER",
    APPROVER = "APPROVER",

