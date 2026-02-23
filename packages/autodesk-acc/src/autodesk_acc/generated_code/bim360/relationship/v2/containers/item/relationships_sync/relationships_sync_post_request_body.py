from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .relationships_sync_post_request_body_filters import RelationshipsSyncPostRequestBody_filters

@dataclass
class RelationshipsSyncPostRequestBody(Parsable):
    # An array of filters on the initial request without a sync token.
    filters: Optional[list[RelationshipsSyncPostRequestBody_filters]] = None
    # The token that can be used to obtain data via the synchronization endpoint.
    sync_token: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RelationshipsSyncPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RelationshipsSyncPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RelationshipsSyncPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .relationships_sync_post_request_body_filters import RelationshipsSyncPostRequestBody_filters

        from .relationships_sync_post_request_body_filters import RelationshipsSyncPostRequestBody_filters

        fields: dict[str, Callable[[Any], None]] = {
            "filters": lambda n : setattr(self, 'filters', n.get_collection_of_object_values(RelationshipsSyncPostRequestBody_filters)),
            "syncToken": lambda n : setattr(self, 'sync_token', n.get_str_value()),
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
        writer.write_collection_of_object_values("filters", self.filters)
        writer.write_str_value("syncToken", self.sync_token)
    

