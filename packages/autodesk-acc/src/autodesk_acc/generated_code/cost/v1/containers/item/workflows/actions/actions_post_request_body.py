from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .actions_post_request_body_association_type import ActionsPostRequestBody_associationType
    from .actions_post_request_body_options import ActionsPostRequestBody_options

@dataclass
class ActionsPostRequestBody(Parsable):
    # Name of the action to perform. The possible actions are from ``GET /actions``.Max length: 255
    action: Optional[str] = None
    # The ID of the item on which to perform the action. For example, change order ID.
    association_id: Optional[str] = None
    # The type of the item on which to perform the action. Possible values: ``FormInstance``, ``OCO``, ``PCO``, ``RCO``, ``RFQ``, ``SCO``, ``Expense``, ``Contract``, ``CostPayment``, ``BudgetPayment``, ``BudgetTransfer``, ``MainContract``, ``DistributionItem``.
    association_type: Optional[ActionsPostRequestBody_associationType] = None
    # Extra data required by the action.
    options: Optional[ActionsPostRequestBody_options] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ActionsPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ActionsPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ActionsPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .actions_post_request_body_association_type import ActionsPostRequestBody_associationType
        from .actions_post_request_body_options import ActionsPostRequestBody_options

        from .actions_post_request_body_association_type import ActionsPostRequestBody_associationType
        from .actions_post_request_body_options import ActionsPostRequestBody_options

        fields: dict[str, Callable[[Any], None]] = {
            "action": lambda n : setattr(self, 'action', n.get_str_value()),
            "associationId": lambda n : setattr(self, 'association_id', n.get_str_value()),
            "associationType": lambda n : setattr(self, 'association_type', n.get_enum_value(ActionsPostRequestBody_associationType)),
            "options": lambda n : setattr(self, 'options', n.get_object_value(ActionsPostRequestBody_options)),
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
        writer.write_str_value("action", self.action)
        writer.write_str_value("associationId", self.association_id)
        writer.write_enum_value("associationType", self.association_type)
        writer.write_object_value("options", self.options)
    

