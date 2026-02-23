from enum import Enum

class FormsGetResponse_data_status(str, Enum):
    Draft = "draft",
    InReview = "inReview",
    Submitted = "submitted",
    Archived = "archived",

