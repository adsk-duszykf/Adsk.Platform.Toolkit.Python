from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class CustomAttributesBatchUpdatePostRequestBody(Parsable):
    # The ID of the custom attribute. To find the ID, call `GET custom-attribute-definitions </en/docs/bim360/v1/reference/http/document-management-custom-attribute-definitions-GET/>`_.
    id: Optional[str] = None
    # The value of the custom attribute. If you are assigning a value to a drop-list attribute, call `GET custom-attribute-definitions </en/docs/bim360/v1/reference/http/document-management-custom-attribute-definitions-GET/>`_ to retrieve a list of possible values. If you are clearing a custom attribute value, assign a ``null`` value to the attribute.- For text field (``string``) attributes, the max length is 255.- Date attributes need to be compliant with ISO8601. Milliseconds are discarded.
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CustomAttributesBatchUpdatePostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CustomAttributesBatchUpdatePostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CustomAttributesBatchUpdatePostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_str_value()),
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
        writer.write_str_value("id", self.id)
        writer.write_str_value("value", self.value)
    

