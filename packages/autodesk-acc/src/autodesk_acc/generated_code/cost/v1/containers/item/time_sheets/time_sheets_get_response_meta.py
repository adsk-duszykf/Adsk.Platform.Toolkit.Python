from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class TimeSheetsGetResponse_meta(Parsable):
    # Total sum of timesheet logs input quantity before given ``trackingItemInstanceId`` and ``endDate`` filter. ``null`` if not applicable.
    total_previous_input_quantity: Optional[float] = None
    # Total sum of timesheet logs output quantity before given ``trackingItemInstanceId`` and ``endDate`` filter. ``null`` if not applicable.
    total_previous_output_quantity: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TimeSheetsGetResponse_meta:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TimeSheetsGetResponse_meta
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TimeSheetsGetResponse_meta()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "totalPreviousInputQuantity": lambda n : setattr(self, 'total_previous_input_quantity', n.get_float_value()),
            "totalPreviousOutputQuantity": lambda n : setattr(self, 'total_previous_output_quantity', n.get_float_value()),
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
        writer.write_float_value("totalPreviousInputQuantity", self.total_previous_input_quantity)
        writer.write_float_value("totalPreviousOutputQuantity", self.total_previous_output_quantity)
    

