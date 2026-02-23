from enum import Enum

class WithBudgetPatchResponse_scope(str, Enum):
    BudgetOnly = "budgetOnly",
    BudgetAndCost = "budgetAndCost",

