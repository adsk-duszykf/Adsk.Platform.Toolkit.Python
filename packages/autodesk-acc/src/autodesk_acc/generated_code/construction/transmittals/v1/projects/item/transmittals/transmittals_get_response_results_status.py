from enum import Enum

class TransmittalsGetResponse_results_status(str, Enum):
    SENDING = "SENDING",
    Recipients = "recipients",
    ExternalMembers = "externalMembers",
    COMPLETED = "COMPLETED",
    FAILED = "FAILED",

