from enum import Enum

class AttachmentsGetResponse_results_attachmentType(str, Enum):
    RfiResponse = "rfiResponse",
    RfiOfficialResponse = "rfiOfficialResponse",
    BridgeFiles = "bridgeFiles",
    RfiWebHiddenFiles = "rfiWebHiddenFiles",

