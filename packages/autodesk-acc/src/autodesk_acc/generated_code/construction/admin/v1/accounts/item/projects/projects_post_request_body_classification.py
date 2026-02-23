from enum import Enum

class ProjectsPostRequestBody_classification(str, Enum):
    Production = "production",
    Template = "template",
    Component = "component",
    Sample = "sample",

