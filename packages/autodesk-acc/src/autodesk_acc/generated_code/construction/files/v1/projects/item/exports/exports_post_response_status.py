from enum import Enum

class ExportsPostResponse_status(str, Enum):
    Successful = "successful",
    Processing = "processing",
    Failed = "failed",

