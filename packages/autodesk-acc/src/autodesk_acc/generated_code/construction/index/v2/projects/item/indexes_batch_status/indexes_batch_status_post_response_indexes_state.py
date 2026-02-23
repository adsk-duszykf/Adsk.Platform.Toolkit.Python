from enum import Enum

class IndexesBatchStatusPostResponse_indexes_state(str, Enum):
    PROCESSING = "PROCESSING",
    FINISHED = "FINISHED",
    FAILED = "FAILED",

