from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ItemsNextCustomIdentifierGetResponse(Parsable):
    # The next available custom identifier for the project.
    next_custom_identifier: Optional[str] = None
    # The last created custom identifier.
    previous_custom_identifier: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemsNextCustomIdentifierGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemsNextCustomIdentifierGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemsNextCustomIdentifierGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "nextCustomIdentifier": lambda n : setattr(self, 'next_custom_identifier', n.get_str_value()),
            "previousCustomIdentifier": lambda n : setattr(self, 'previous_custom_identifier', n.get_str_value()),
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
        writer.write_str_value("nextCustomIdentifier", self.next_custom_identifier)
        writer.write_str_value("previousCustomIdentifier", self.previous_custom_identifier)
    

