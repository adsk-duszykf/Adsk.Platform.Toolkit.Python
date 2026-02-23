from enum import Enum

class AttachmentsPostResponse_type(str, Enum):
    Upload = "Upload",
    DocsFile = "DocsFile",
    Reference = "Reference",
    Document = "Document",

