from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .budgets_contracts_link_post_request_body_create import BudgetsContractsLinkPostRequestBody_create
    from .budgets_contracts_link_post_request_body_remove import BudgetsContractsLinkPostRequestBody_remove

@dataclass
class BudgetsContractsLinkPostRequestBody(Parsable):
    # The create property
    create: Optional[list[BudgetsContractsLinkPostRequestBody_create]] = None
    # The remove property
    remove: Optional[list[BudgetsContractsLinkPostRequestBody_remove]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BudgetsContractsLinkPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BudgetsContractsLinkPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BudgetsContractsLinkPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .budgets_contracts_link_post_request_body_create import BudgetsContractsLinkPostRequestBody_create
        from .budgets_contracts_link_post_request_body_remove import BudgetsContractsLinkPostRequestBody_remove

        from .budgets_contracts_link_post_request_body_create import BudgetsContractsLinkPostRequestBody_create
        from .budgets_contracts_link_post_request_body_remove import BudgetsContractsLinkPostRequestBody_remove

        fields: dict[str, Callable[[Any], None]] = {
            "create": lambda n : setattr(self, 'create', n.get_collection_of_object_values(BudgetsContractsLinkPostRequestBody_create)),
            "remove": lambda n : setattr(self, 'remove', n.get_collection_of_object_values(BudgetsContractsLinkPostRequestBody_remove)),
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
        writer.write_collection_of_object_values("create", self.create)
        writer.write_collection_of_object_values("remove", self.remove)
    

