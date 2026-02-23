from enum import Enum

class ChangeOrderPatchRequestBody_scope(str, Enum):
    Out = "out",
    In_ = "in",
    Tbd = "tbd",
    BudgetOnly = "budgetOnly",
    Contingency = "contingency",

