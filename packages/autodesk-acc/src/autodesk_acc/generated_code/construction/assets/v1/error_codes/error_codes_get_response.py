from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .error_codes_get_response_pagination import ErrorCodesGetResponse_pagination
    from .error_codes_get_response_results import ErrorCodesGetResponse_results

@dataclass
class ErrorCodesGetResponse(Parsable):
    # The pagination object.
    pagination: Optional[ErrorCodesGetResponse_pagination] = None
    # A list of Assets API errors.
    results: Optional[list[ErrorCodesGetResponse_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ErrorCodesGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ErrorCodesGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ErrorCodesGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_codes_get_response_pagination import ErrorCodesGetResponse_pagination
        from .error_codes_get_response_results import ErrorCodesGetResponse_results

        from .error_codes_get_response_pagination import ErrorCodesGetResponse_pagination
        from .error_codes_get_response_results import ErrorCodesGetResponse_results

        fields: dict[str, Callable[[Any], None]] = {
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(ErrorCodesGetResponse_pagination)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(ErrorCodesGetResponse_results)),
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
    

