from enum import Enum

class MetadataGetResponse_versions_status(str, Enum):
    Completed = "Completed",
    InProgress = "In Progress",
    Failed = "Failed",

