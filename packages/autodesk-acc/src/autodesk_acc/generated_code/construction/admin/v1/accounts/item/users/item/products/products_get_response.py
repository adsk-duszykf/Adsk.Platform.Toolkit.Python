from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .products_get_response_pagination import ProductsGetResponse_pagination
    from .products_get_response_results import ProductsGetResponse_results

@dataclass
class ProductsGetResponse(Parsable):
    # Contains pagination details for the records returned by the endpoint.
    pagination: Optional[ProductsGetResponse_pagination] = None
    # A list of ACC products the user is associated with.
    results: Optional[list[ProductsGetResponse_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProductsGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProductsGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProductsGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .products_get_response_pagination import ProductsGetResponse_pagination
        from .products_get_response_results import ProductsGetResponse_results

        from .products_get_response_pagination import ProductsGetResponse_pagination
        from .products_get_response_results import ProductsGetResponse_results

        fields: dict[str, Callable[[Any], None]] = {
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(ProductsGetResponse_pagination)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(ProductsGetResponse_results)),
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
    

