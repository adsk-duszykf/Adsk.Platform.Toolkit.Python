from enum import Enum

class WithTakeoffItemGetResponse_type(str, Enum):
    COUNT = "COUNT",
    DISTANCE = "DISTANCE",
    AREA = "AREA",
    SELECT = "SELECT",
    LINEAR = "LINEAR",
    BIM = "BIM",

