from enum import Enum

class WithChangeOrderGetResponse_results_scope(str, Enum):
    Out = "out",
    In_ = "in",
    Tbd = "tbd",
    BudgetOnly = "budgetOnly",
    Contingency = "contingency",

