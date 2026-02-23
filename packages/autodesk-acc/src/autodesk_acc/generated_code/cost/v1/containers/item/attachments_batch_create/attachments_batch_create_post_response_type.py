from enum import Enum

class AttachmentsBatchCreatePostResponse_type(str, Enum):
    Upload = "Upload",
    DocsFile = "DocsFile",
    Reference = "Reference",
    Document = "Document",

