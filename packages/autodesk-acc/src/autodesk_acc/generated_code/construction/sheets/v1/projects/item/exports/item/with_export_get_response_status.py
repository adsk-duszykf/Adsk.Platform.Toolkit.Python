from enum import Enum

class WithExportGetResponse_status(str, Enum):
    Successful = "successful",
    Processing = "processing",
    Failed = "failed",

