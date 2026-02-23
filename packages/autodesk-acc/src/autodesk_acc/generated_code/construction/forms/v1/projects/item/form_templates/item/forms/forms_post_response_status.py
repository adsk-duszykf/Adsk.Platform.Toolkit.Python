from enum import Enum

class FormsPostResponse_status(str, Enum):
    Draft = "draft",
    InReview = "inReview",
    Submitted = "submitted",
    Archived = "archived",

