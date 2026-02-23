from enum import Enum

class PostInsertOptionQueryParameterType(str, Enum):
    TargetNodeId = "targetNodeId",
    InsertOption = "insertOption",
    After = "After",
    Before = "Before",

