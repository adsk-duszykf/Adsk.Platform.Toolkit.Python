from enum import Enum

class ReviewsGetResponse_results_status(str, Enum):
    OPEN = "OPEN",
    CLOSED = "CLOSED",
    VOID = "VOID",
    FAILED = "FAILED",

