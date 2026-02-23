from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .segment_values_get_response_pagination import SegmentValuesGetResponse_pagination
    from .segment_values_get_response_results import SegmentValuesGetResponse_results

@dataclass
class SegmentValuesGetResponse(Parsable):
    # Pagination metadata for the current response.
    pagination: Optional[SegmentValuesGetResponse_pagination] = None
    # The detailed segment definition values
    results: Optional[list[SegmentValuesGetResponse_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SegmentValuesGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SegmentValuesGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SegmentValuesGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .segment_values_get_response_pagination import SegmentValuesGetResponse_pagination
        from .segment_values_get_response_results import SegmentValuesGetResponse_results

        from .segment_values_get_response_pagination import SegmentValuesGetResponse_pagination
        from .segment_values_get_response_results import SegmentValuesGetResponse_results

        fields: dict[str, Callable[[Any], None]] = {
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(SegmentValuesGetResponse_pagination)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(SegmentValuesGetResponse_results)),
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
    

