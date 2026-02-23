from enum import Enum

class ReviewsPostResponse_status(str, Enum):
    OPEN = "OPEN",
    CLOSED = "CLOSED",
    VOID = "VOID",
    FAILED = "FAILED",

