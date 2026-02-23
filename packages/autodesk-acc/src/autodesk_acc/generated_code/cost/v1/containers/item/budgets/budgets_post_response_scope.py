from enum import Enum

class BudgetsPostResponse_scope(str, Enum):
    BudgetOnly = "budgetOnly",
    BudgetAndCost = "budgetAndCost",

