from enum import Enum

class WithItemIdTransitionPostResponse_stateId(str, Enum):
    Sbc = "sbc",
    Mgr = "mgr",
    Rev = "rev",
    Void = "void",
    Draft = "draft",

