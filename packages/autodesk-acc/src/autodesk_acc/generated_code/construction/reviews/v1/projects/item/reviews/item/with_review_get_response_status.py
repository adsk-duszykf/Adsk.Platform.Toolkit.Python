from enum import Enum

class WithReviewGetResponse_status(str, Enum):
    OPEN = "OPEN",
    CLOSED = "CLOSED",
    VOID = "VOID",
    FAILED = "FAILED",

