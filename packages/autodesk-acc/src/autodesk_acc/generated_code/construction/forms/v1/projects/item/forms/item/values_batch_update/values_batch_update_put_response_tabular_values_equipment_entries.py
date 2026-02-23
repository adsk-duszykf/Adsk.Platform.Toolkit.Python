from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ValuesBatchUpdatePutResponse_tabularValues_equipmentEntries(Parsable):
    # Indicates if the equipment log row has been deleted.
    deleted: Optional[bool] = None
    # Text describing the equipment utilized.
    description: Optional[str] = None
    # Unique identifier for the equipment log row.
    id: Optional[str] = None
    # Text indicating the equipment utilized.
    item: Optional[str] = None
    # The amount of equipment utilized.
    quantity: Optional[float] = None
    # The total time all equipment was utilized (in milliseconds).
    timespan: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ValuesBatchUpdatePutResponse_tabularValues_equipmentEntries:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ValuesBatchUpdatePutResponse_tabularValues_equipmentEntries
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ValuesBatchUpdatePutResponse_tabularValues_equipmentEntries()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "deleted": lambda n : setattr(self, 'deleted', n.get_bool_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "item": lambda n : setattr(self, 'item', n.get_str_value()),
            "quantity": lambda n : setattr(self, 'quantity', n.get_float_value()),
            "timespan": lambda n : setattr(self, 'timespan', n.get_int_value()),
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
        writer.write_bool_value("deleted", self.deleted)
        writer.write_str_value("description", self.description)
        writer.write_str_value("id", self.id)
        writer.write_str_value("item", self.item)
        writer.write_float_value("quantity", self.quantity)
        writer.write_int_value("timespan", self.timespan)
    

