from enum import Enum

class WithItemGetResponse_stateId(str, Enum):
    Sbc = "sbc",
    Mgr = "mgr",
    Rev = "rev",
    Void = "void",
    Draft = "draft",

