from enum import Enum

class WithQueryGetResponse_state(str, Enum):
    PROCESSING = "PROCESSING",
    FINISHED = "FINISHED",
    FAILED = "FAILED",

