from enum import Enum

class ItemsPostResponse_stateId(str, Enum):
    Sbc = "sbc",
    Mgr = "mgr",
    Rev = "rev",
    Void = "void",
    Draft = "draft",

