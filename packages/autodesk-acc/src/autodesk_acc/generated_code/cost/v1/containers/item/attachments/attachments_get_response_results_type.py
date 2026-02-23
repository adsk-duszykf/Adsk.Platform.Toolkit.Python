from enum import Enum

class AttachmentsGetResponse_results_type(str, Enum):
    Upload = "Upload",
    DocsFile = "DocsFile",
    Reference = "Reference",
    Document = "Document",

