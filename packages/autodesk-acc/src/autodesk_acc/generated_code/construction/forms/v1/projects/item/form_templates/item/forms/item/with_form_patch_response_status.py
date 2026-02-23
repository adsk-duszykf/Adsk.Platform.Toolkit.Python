from enum import Enum

class WithFormPatchResponse_status(str, Enum):
    Draft = "draft",
    InReview = "inReview",
    Submitted = "submitted",
    Archived = "archived",

