from enum import Enum

class WithCostItemPatchResponse_scope(str, Enum):
    Out = "out",
    In_ = "in",
    Tbd = "tbd",
    BudgetOnly = "budgetOnly",
    Contingency = "contingency",

