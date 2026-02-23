from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .takeoff_items_get_response_results_property_values_value_any_of import TakeoffItemsGetResponse_results_propertyValues_value_anyOf

@dataclass
class TakeoffItemsGetResponse_results_propertyValues_value(Parsable):
    """
    The value of a takeoff instance.
    """
    # The value of a takeoff instance.
    any_of: Optional[TakeoffItemsGetResponse_results_propertyValues_value_anyOf] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TakeoffItemsGetResponse_results_propertyValues_value:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TakeoffItemsGetResponse_results_propertyValues_value
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TakeoffItemsGetResponse_results_propertyValues_value()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .takeoff_items_get_response_results_property_values_value_any_of import TakeoffItemsGetResponse_results_propertyValues_value_anyOf

        from .takeoff_items_get_response_results_property_values_value_any_of import TakeoffItemsGetResponse_results_propertyValues_value_anyOf

        fields: dict[str, Callable[[Any], None]] = {
            "anyOf": lambda n : setattr(self, 'any_of', n.get_object_value(TakeoffItemsGetResponse_results_propertyValues_value_anyOf)),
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
        writer.write_object_value("anyOf", self.any_of)
    

