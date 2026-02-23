from enum import Enum

class WorkflowsGetResponse_results_steps_type(str, Enum):
    INITIATOR = "INITIATOR",
    REVIEWER = "REVIEWER",
    APPROVER = "APPROVER",

