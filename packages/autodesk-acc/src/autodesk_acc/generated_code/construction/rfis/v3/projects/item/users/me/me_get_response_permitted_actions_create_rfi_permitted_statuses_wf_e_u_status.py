from enum import Enum

class MeGetResponse_permittedActions_createRfi_permittedStatuses_wfEU_status(str, Enum):
    Draft = "draft",
    Submitted = "submitted",
    OpenRev1 = "openRev1",
    OpenRev2 = "openRev2",
    AnsweredRev1 = "answeredRev1",
    AnsweredManager = "answeredManager",
    Closed = "closed",
    Void = "void",

