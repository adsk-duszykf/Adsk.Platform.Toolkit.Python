from enum import Enum

class BudgetsImportPostRequestBody_data_scope(str, Enum):
    BudgetOnly = "budgetOnly",
    BudgetAndCost = "budgetAndCost",

