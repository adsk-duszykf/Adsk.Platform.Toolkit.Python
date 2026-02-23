from enum import Enum

class QueriesPostResponse_state(str, Enum):
    PROCESSING = "PROCESSING",
    FINISHED = "FINISHED",
    FAILED = "FAILED",

