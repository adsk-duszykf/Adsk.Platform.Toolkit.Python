from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .takeoff_items_get_response_results_content_view_version import TakeoffItemsGetResponse_results_contentView_version

@dataclass
class TakeoffItemsGetResponse_results_contentView(Parsable):
    """
    The content view reference that this item is associated with.
    """
    # The content view ID.
    id: Optional[UUID] = None
    # The content view version.
    version: Optional[TakeoffItemsGetResponse_results_contentView_version] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TakeoffItemsGetResponse_results_contentView:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TakeoffItemsGetResponse_results_contentView
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TakeoffItemsGetResponse_results_contentView()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .takeoff_items_get_response_results_content_view_version import TakeoffItemsGetResponse_results_contentView_version

        from .takeoff_items_get_response_results_content_view_version import TakeoffItemsGetResponse_results_contentView_version

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "version": lambda n : setattr(self, 'version', n.get_object_value(TakeoffItemsGetResponse_results_contentView_version)),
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
        writer.write_uuid_value("id", self.id)
        writer.write_object_value("version", self.version)
    

