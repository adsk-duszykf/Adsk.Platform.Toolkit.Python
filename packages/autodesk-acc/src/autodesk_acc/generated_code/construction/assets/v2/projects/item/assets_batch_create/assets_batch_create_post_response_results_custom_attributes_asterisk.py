from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class AssetsBatchCreatePostResponse_results_customAttributes_Asterisk(Parsable):
    # An array of String values
    one: Optional[list[str]] = None
    # A Boolean value
    two: Optional[bool] = None
    # A String valueMax length: 250
    zero: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AssetsBatchCreatePostResponse_results_customAttributes_Asterisk:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AssetsBatchCreatePostResponse_results_customAttributes_Asterisk
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AssetsBatchCreatePostResponse_results_customAttributes_Asterisk()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "1": lambda n : setattr(self, 'one', n.get_collection_of_primitive_values(str)),
            "2": lambda n : setattr(self, 'two', n.get_bool_value()),
            "0": lambda n : setattr(self, 'zero', n.get_str_value()),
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
        writer.write_collection_of_primitive_values("1", self.one)
        writer.write_bool_value("2", self.two)
        writer.write_str_value("0", self.zero)
    

