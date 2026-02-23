from enum import Enum

class WithIssuePatchRequestBody_status(str, Enum):
    IssueNewPermittedStatuses = "issue.new.permittedStatuses",
    Draft = "draft",
    Open = "open",
    Pending = "pending",
    In_progress = "in_progress",
    Completed = "completed",
    In_review = "in_review",
    Not_approved = "not_approved",
    In_dispute = "in_dispute",
    Closed = "closed",

