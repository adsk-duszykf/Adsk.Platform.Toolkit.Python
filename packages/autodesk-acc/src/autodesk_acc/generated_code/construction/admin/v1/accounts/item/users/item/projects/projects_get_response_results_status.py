from enum import Enum

class ProjectsGetResponse_results_status(str, Enum):
    Active = "active",
    Pending = "pending",
    Archived = "archived",
    Suspended = "suspended",

