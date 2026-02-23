from enum import Enum

class ApprovalStatusesGetResponse_results_review_status(str, Enum):
    OPEN = "OPEN",
    CLOSED = "CLOSED",
    VOID = "VOID",
    FAILED = "FAILED",

