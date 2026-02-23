from enum import Enum

class WithSubCostItemsPatchResponse_type(str, Enum):
    Estimated = "estimated",
    Proposed = "proposed",
    Submitted = "submitted",
    Approved = "approved",
    Committed = "committed",

