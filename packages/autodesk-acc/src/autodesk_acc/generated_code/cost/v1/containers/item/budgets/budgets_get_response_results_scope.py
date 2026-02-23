from enum import Enum

class BudgetsGetResponse_results_scope(str, Enum):
    BudgetOnly = "budgetOnly",
    BudgetAndCost = "budgetAndCost",

