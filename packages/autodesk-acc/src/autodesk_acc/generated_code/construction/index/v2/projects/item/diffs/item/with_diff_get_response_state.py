from enum import Enum

class WithDiffGetResponse_state(str, Enum):
    PROCESSING = "PROCESSING",
    FINISHED = "FINISHED",
    FAILED = "FAILED",

