from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class BudgetsContractsLinkPostRequestBody_create(Parsable):
    # ID of the Budget to which the contract should be linked.
    budget_id: Optional[UUID] = None
    # ID of the Contract to which the budget to link.
    contract_id: Optional[UUID] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BudgetsContractsLinkPostRequestBody_create:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BudgetsContractsLinkPostRequestBody_create
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BudgetsContractsLinkPostRequestBody_create()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "budgetId": lambda n : setattr(self, 'budget_id', n.get_uuid_value()),
            "contractId": lambda n : setattr(self, 'contract_id', n.get_uuid_value()),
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
        writer.write_uuid_value("budgetId", self.budget_id)
        writer.write_uuid_value("contractId", self.contract_id)
    

