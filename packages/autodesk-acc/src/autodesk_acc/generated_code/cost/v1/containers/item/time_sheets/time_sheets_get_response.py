from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .time_sheets_get_response_meta import TimeSheetsGetResponse_meta
    from .time_sheets_get_response_pagination import TimeSheetsGetResponse_pagination
    from .time_sheets_get_response_results import TimeSheetsGetResponse_results

@dataclass
class TimeSheetsGetResponse(Parsable):
    # The meta property
    meta: Optional[TimeSheetsGetResponse_meta] = None
    # Contains pagination information when data is returned page by page.
    pagination: Optional[TimeSheetsGetResponse_pagination] = None
    # The timesheet list.
    results: Optional[list[TimeSheetsGetResponse_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TimeSheetsGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TimeSheetsGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TimeSheetsGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .time_sheets_get_response_meta import TimeSheetsGetResponse_meta
        from .time_sheets_get_response_pagination import TimeSheetsGetResponse_pagination
        from .time_sheets_get_response_results import TimeSheetsGetResponse_results

        from .time_sheets_get_response_meta import TimeSheetsGetResponse_meta
        from .time_sheets_get_response_pagination import TimeSheetsGetResponse_pagination
        from .time_sheets_get_response_results import TimeSheetsGetResponse_results

        fields: dict[str, Callable[[Any], None]] = {
            "meta": lambda n : setattr(self, 'meta', n.get_object_value(TimeSheetsGetResponse_meta)),
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(TimeSheetsGetResponse_pagination)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(TimeSheetsGetResponse_results)),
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
        writer.write_object_value("meta", self.meta)
        writer.write_object_value("pagination", self.pagination)
        writer.write_collection_of_object_values("results", self.results)
    

