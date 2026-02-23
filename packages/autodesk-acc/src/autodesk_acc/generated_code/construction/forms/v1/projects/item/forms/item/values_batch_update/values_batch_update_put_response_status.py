from enum import Enum

class ValuesBatchUpdatePutResponse_status(str, Enum):
    Draft = "draft",
    InReview = "inReview",
    Submitted = "submitted",
    Archived = "archived",

