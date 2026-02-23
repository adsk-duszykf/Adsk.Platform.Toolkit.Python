from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class CostItemsAttachPostRequestBody(Parsable):
    # The ID of the change order to which the cost item will be attached.
    change_order_id: Optional[UUID] = None
    # The ID of the cost item to attach.
    cost_item_id: Optional[UUID] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CostItemsAttachPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CostItemsAttachPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CostItemsAttachPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "changeOrderId": lambda n : setattr(self, 'change_order_id', n.get_uuid_value()),
            "costItemId": lambda n : setattr(self, 'cost_item_id', n.get_uuid_value()),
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
        writer.write_uuid_value("changeOrderId", self.change_order_id)
        writer.write_uuid_value("costItemId", self.cost_item_id)
    

