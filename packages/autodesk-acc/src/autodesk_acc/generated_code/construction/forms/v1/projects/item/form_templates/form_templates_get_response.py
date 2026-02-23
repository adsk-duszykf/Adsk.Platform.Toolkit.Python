from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .form_templates_get_response_data import FormTemplatesGetResponse_data
    from .form_templates_get_response_pagination import FormTemplatesGetResponse_pagination

@dataclass
class FormTemplatesGetResponse(Parsable):
    # List of form templates in the project.
    data: Optional[list[FormTemplatesGetResponse_data]] = None
    # Request pagination information.
    pagination: Optional[FormTemplatesGetResponse_pagination] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> FormTemplatesGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: FormTemplatesGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return FormTemplatesGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .form_templates_get_response_data import FormTemplatesGetResponse_data
        from .form_templates_get_response_pagination import FormTemplatesGetResponse_pagination

        from .form_templates_get_response_data import FormTemplatesGetResponse_data
        from .form_templates_get_response_pagination import FormTemplatesGetResponse_pagination

        fields: dict[str, Callable[[Any], None]] = {
            "data": lambda n : setattr(self, 'data', n.get_collection_of_object_values(FormTemplatesGetResponse_data)),
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(FormTemplatesGetResponse_pagination)),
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
        writer.write_collection_of_object_values("data", self.data)
        writer.write_object_value("pagination", self.pagination)
    

