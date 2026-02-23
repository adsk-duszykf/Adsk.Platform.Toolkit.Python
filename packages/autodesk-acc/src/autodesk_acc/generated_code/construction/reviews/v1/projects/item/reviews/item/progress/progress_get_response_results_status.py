from enum import Enum

class ProgressGetResponse_results_status(str, Enum):
    CLAIMED = "CLAIMED",
    UNCLAIMED = "UNCLAIMED",
    SUBMITTED = "SUBMITTED",
    VOID = "VOID",

