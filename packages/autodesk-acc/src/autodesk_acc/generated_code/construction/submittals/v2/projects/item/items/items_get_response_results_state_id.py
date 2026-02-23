from enum import Enum

class ItemsGetResponse_results_stateId(str, Enum):
    Sbc = "sbc",
    Mgr = "mgr",
    Rev = "rev",
    Void = "void",
    Draft = "draft",

