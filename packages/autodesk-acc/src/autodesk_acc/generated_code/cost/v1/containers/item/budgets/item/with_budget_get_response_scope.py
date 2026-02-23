from enum import Enum

class WithBudgetGetResponse_scope(str, Enum):
    BudgetOnly = "budgetOnly",
    BudgetAndCost = "budgetAndCost",

