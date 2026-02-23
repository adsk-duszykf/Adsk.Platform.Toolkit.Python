from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .relationships_writable_get_response_entity_types_allow import RelationshipsWritableGetResponse_entityTypes_allow

@dataclass
class RelationshipsWritableGetResponse_entityTypes(Parsable):
    # The allow list for the entity type.
    allow: Optional[list[RelationshipsWritableGetResponse_entityTypes_allow]] = None
    # An individual entity type.For example: ``asset``.
    entity_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RelationshipsWritableGetResponse_entityTypes:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RelationshipsWritableGetResponse_entityTypes
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RelationshipsWritableGetResponse_entityTypes()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .relationships_writable_get_response_entity_types_allow import RelationshipsWritableGetResponse_entityTypes_allow

        from .relationships_writable_get_response_entity_types_allow import RelationshipsWritableGetResponse_entityTypes_allow

        fields: dict[str, Callable[[Any], None]] = {
            "allow": lambda n : setattr(self, 'allow', n.get_collection_of_object_values(RelationshipsWritableGetResponse_entityTypes_allow)),
            "entityType": lambda n : setattr(self, 'entity_type', n.get_str_value()),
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
        writer.write_collection_of_object_values("allow", self.allow)
        writer.write_str_value("entityType", self.entity_type)
    

