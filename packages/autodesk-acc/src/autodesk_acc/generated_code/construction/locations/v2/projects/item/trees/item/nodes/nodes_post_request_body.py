from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .nodes_post_request_body_type import NodesPostRequestBody_type

@dataclass
class NodesPostRequestBody(Parsable):
    # The barcode that represents this LBS node. This value must be unique per project.Max length: 255
    barcode: Optional[str] = None
    # Not relevant
    description: Optional[str] = None
    # The name of this LBS node.Max length: 255
    name: Optional[str] = None
    # The identifier of the parent node of this LBS node.
    parent_id: Optional[UUID] = None
    # The type of this LBS node. Note that only ``Area`` is a currently supported request value.Possible values: ``Area``, ``Level``, ``Root``
    type: Optional[NodesPostRequestBody_type] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> NodesPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: NodesPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return NodesPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .nodes_post_request_body_type import NodesPostRequestBody_type

        from .nodes_post_request_body_type import NodesPostRequestBody_type

        fields: dict[str, Callable[[Any], None]] = {
            "barcode": lambda n : setattr(self, 'barcode', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "parentId": lambda n : setattr(self, 'parent_id', n.get_uuid_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(NodesPostRequestBody_type)),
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
        writer.write_str_value("barcode", self.barcode)
        writer.write_str_value("description", self.description)
        writer.write_str_value("name", self.name)
        writer.write_uuid_value("parentId", self.parent_id)
        writer.write_enum_value("type", self.type)
    

