from enum import Enum

class DiffsBatchStatusPostResponse_diffs_state(str, Enum):
    PROCESSING = "PROCESSING",
    FINISHED = "FINISHED",
    FAILED = "FAILED",

