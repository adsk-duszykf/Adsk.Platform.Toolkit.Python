from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .requests_get_response_pagination import RequestsGetResponse_pagination
    from .requests_get_response_results import RequestsGetResponse_results

@dataclass
class RequestsGetResponse(Parsable):
    # Information about the pagination used to return the results array.
    pagination: Optional[RequestsGetResponse_pagination] = None
    # The returned array of data request records.
    results: Optional[list[RequestsGetResponse_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RequestsGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RequestsGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RequestsGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .requests_get_response_pagination import RequestsGetResponse_pagination
        from .requests_get_response_results import RequestsGetResponse_results

        from .requests_get_response_pagination import RequestsGetResponse_pagination
        from .requests_get_response_results import RequestsGetResponse_results

        fields: dict[str, Callable[[Any], None]] = {
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(RequestsGetResponse_pagination)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(RequestsGetResponse_results)),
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
    

