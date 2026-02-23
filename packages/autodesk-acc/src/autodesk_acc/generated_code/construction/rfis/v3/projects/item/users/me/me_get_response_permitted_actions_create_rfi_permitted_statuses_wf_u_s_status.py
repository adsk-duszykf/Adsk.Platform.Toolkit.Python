from enum import Enum

class MeGetResponse_permittedActions_createRfi_permittedStatuses_wfUS_status(str, Enum):
    Draft = "draft",
    Submitted = "submitted",
    Open = "open",
    Answered = "answered",
    Rejected = "rejected",
    Closed = "closed",
    Void = "void",

