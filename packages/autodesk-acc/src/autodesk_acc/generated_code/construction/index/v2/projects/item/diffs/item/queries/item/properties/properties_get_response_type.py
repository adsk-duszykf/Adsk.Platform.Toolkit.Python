from enum import Enum

class PropertiesGetResponse_type(str, Enum):
    OBJECT_ADDED = "OBJECT_ADDED",
    OBJECT_REMOVED = "OBJECT_REMOVED",
    OBJECT_CHANGED = "OBJECT_CHANGED",

