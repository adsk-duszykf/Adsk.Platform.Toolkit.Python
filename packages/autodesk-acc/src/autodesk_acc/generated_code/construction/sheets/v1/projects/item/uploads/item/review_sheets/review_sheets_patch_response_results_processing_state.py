from enum import Enum

class ReviewSheetsPatchResponse_results_processingState(str, Enum):
    PROCESSING = "PROCESSING",
    AUDITING = "AUDITING",
    ROTATING = "ROTATING",
    READY = "READY",
    FAILED = "FAILED",
    PUBLISHING = "PUBLISHING",

