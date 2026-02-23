from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .sub_cost_items_post_request_body_type import SubCostItemsPostRequestBody_type

@dataclass
class SubCostItemsPostRequestBody(Parsable):
    # A user-defined identifier for the sub cost item, used for categorization or identification.If the sub cost item is created by copying from another model, for example, ``Contract SOV``, it will inherit the code from the source model. Otherwise, it must be manually assigned.To verify the code is unique, call `GET sub-cost-items </en/docs/bim360/v1/reference/http/cost-sub-cost-items-GET/>`_.Max length: 255
    code: Optional[str] = None
    # The recorded input quantity, typically used in performance tracking. For example, in labor tracking, ``inputQuantity`` represents man-hours utilized.
    input_quantity: Optional[float] = None
    # The name to give to the sub cost item.Max length: 1024
    name: Optional[str] = None
    # The unique ID of the parent sub cost item. Set this to ``null`` if there is no parent sub cost item.To find the parent ID, call `GET sub-cost-items </en/docs/bim360/v1/reference/http/cost-sub-cost-items-GET/>`_.
    parent_id: Optional[str] = None
    # Determines the order in which the sub cost item appears relative to its sibling sub cost items in the UI. It is used for display purposes only. If a new sub cost item is assigned a position that already exists, the system shifts existing items downward to maintain order.
    position: Optional[float] = None
    # The planned number of units for the sub cost item.
    quantity: Optional[float] = None
    # The classification of the sub cost item that indicates its role in cost tracking and approval workflows. Possible values: ``estimated``, ``proposed``, ``submitted``, ``approved``, ``committed``.Max length: 255
    type: Optional[SubCostItemsPostRequestBody_type] = None
    # The unit of measurement for the sub cost item. This value is configured in the ``Unit of measure`` settings for the project. Common units include ``ea`` (Each), ``gal`` (Gallon), and various volume, length, and time measurements.Max length: 1024
    unit: Optional[str] = None
    # The price per unit of the sub cost item.
    unit_price: Optional[float] = None
    # The total value of the sub cost item, calculated as ``quantity`` * ``unitPrice``.
    value: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubCostItemsPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubCostItemsPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubCostItemsPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .sub_cost_items_post_request_body_type import SubCostItemsPostRequestBody_type

        from .sub_cost_items_post_request_body_type import SubCostItemsPostRequestBody_type

        fields: dict[str, Callable[[Any], None]] = {
            "code": lambda n : setattr(self, 'code', n.get_str_value()),
            "inputQuantity": lambda n : setattr(self, 'input_quantity', n.get_float_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "parentId": lambda n : setattr(self, 'parent_id', n.get_str_value()),
            "position": lambda n : setattr(self, 'position', n.get_float_value()),
            "quantity": lambda n : setattr(self, 'quantity', n.get_float_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(SubCostItemsPostRequestBody_type)),
            "unit": lambda n : setattr(self, 'unit', n.get_str_value()),
            "unitPrice": lambda n : setattr(self, 'unit_price', n.get_float_value()),
            "value": lambda n : setattr(self, 'value', n.get_float_value()),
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
        writer.write_str_value("code", self.code)
        writer.write_float_value("inputQuantity", self.input_quantity)
        writer.write_str_value("name", self.name)
        writer.write_str_value("parentId", self.parent_id)
        writer.write_float_value("position", self.position)
        writer.write_float_value("quantity", self.quantity)
        writer.write_enum_value("type", self.type)
        writer.write_str_value("unit", self.unit)
        writer.write_float_value("unitPrice", self.unit_price)
        writer.write_float_value("value", self.value)
    

