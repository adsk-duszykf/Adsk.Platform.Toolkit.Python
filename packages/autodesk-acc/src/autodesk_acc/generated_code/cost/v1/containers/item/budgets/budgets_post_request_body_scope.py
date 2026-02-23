from enum import Enum

class BudgetsPostRequestBody_scope(str, Enum):
    BudgetOnly = "budgetOnly",
    BudgetAndCost = "budgetAndCost",

