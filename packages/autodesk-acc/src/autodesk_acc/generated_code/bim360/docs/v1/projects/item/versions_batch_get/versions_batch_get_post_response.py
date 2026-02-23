from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .versions_batch_get_post_response_errors import VersionsBatchGetPostResponse_errors
    from .versions_batch_get_post_response_results import VersionsBatchGetPostResponse_results

@dataclass
class VersionsBatchGetPostResponse(Parsable):
    # The list of errors.
    errors: Optional[list[VersionsBatchGetPostResponse_errors]] = None
    # The list of results.
    results: Optional[list[VersionsBatchGetPostResponse_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VersionsBatchGetPostResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VersionsBatchGetPostResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VersionsBatchGetPostResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .versions_batch_get_post_response_errors import VersionsBatchGetPostResponse_errors
        from .versions_batch_get_post_response_results import VersionsBatchGetPostResponse_results

        from .versions_batch_get_post_response_errors import VersionsBatchGetPostResponse_errors
        from .versions_batch_get_post_response_results import VersionsBatchGetPostResponse_results

        fields: dict[str, Callable[[Any], None]] = {
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(VersionsBatchGetPostResponse_errors)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(VersionsBatchGetPostResponse_results)),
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
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_collection_of_object_values("results", self.results)
    

