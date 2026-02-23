from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .projects_post_request_body_template_options_field import ProjectsPostRequestBody_template_options_field

@dataclass
class ProjectsPostRequestBody_template_options(Parsable):
    """
    Information about what to include when cloning a project template.
    """
    # Project template options specific to classic field.
    field: Optional[ProjectsPostRequestBody_template_options_field] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProjectsPostRequestBody_template_options:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProjectsPostRequestBody_template_options
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProjectsPostRequestBody_template_options()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .projects_post_request_body_template_options_field import ProjectsPostRequestBody_template_options_field

        from .projects_post_request_body_template_options_field import ProjectsPostRequestBody_template_options_field

        fields: dict[str, Callable[[Any], None]] = {
            "field": lambda n : setattr(self, 'field', n.get_object_value(ProjectsPostRequestBody_template_options_field)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value("field", self.field)
    

