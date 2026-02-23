from enum import Enum

class RfiTypesGetResponse_results_status(str, Enum):
    Active = "active",
    Inactive = "inactive",
    Hidden = "hidden",

