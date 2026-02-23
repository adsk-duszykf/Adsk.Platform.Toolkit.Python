from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .payment_items_get_response_pagination import PaymentItemsGetResponse_pagination
    from .payment_items_get_response_results import PaymentItemsGetResponse_results

@dataclass
class PaymentItemsGetResponse(Parsable):
    # Contains pagination information when data is returned page by page.
    pagination: Optional[PaymentItemsGetResponse_pagination] = None
    # The detail items in the payment.
    results: Optional[list[PaymentItemsGetResponse_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentItemsGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentItemsGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentItemsGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .payment_items_get_response_pagination import PaymentItemsGetResponse_pagination
        from .payment_items_get_response_results import PaymentItemsGetResponse_results

        from .payment_items_get_response_pagination import PaymentItemsGetResponse_pagination
        from .payment_items_get_response_results import PaymentItemsGetResponse_results

        fields: dict[str, Callable[[Any], None]] = {
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(PaymentItemsGetResponse_pagination)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(PaymentItemsGetResponse_results)),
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
        writer.write_object_value("pagination", self.pagination)
        writer.write_collection_of_object_values("results", self.results)
    

