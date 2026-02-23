from enum import Enum

class AttachmentsPostRequestBody_type(str, Enum):
    Upload = "Upload",
    DocsFile = "DocsFile",
    Reference = "Reference",
    Document = "Document",

