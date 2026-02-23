from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .sheets_batch_restore_post_response_errors import SheetsBatchRestorePostResponse_errors
    from .sheets_batch_restore_post_response_results import SheetsBatchRestorePostResponse_results

@dataclass
class SheetsBatchRestorePostResponse(Parsable):
    # The list of sheets that were not restored.Sheets are usually not restored because a sheet with the same number exists in the version set.
    errors: Optional[list[SheetsBatchRestorePostResponse_errors]] = None
    # The list of sheets that were successfully restored.
    results: Optional[list[SheetsBatchRestorePostResponse_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SheetsBatchRestorePostResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SheetsBatchRestorePostResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SheetsBatchRestorePostResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .sheets_batch_restore_post_response_errors import SheetsBatchRestorePostResponse_errors
        from .sheets_batch_restore_post_response_results import SheetsBatchRestorePostResponse_results

        from .sheets_batch_restore_post_response_errors import SheetsBatchRestorePostResponse_errors
        from .sheets_batch_restore_post_response_results import SheetsBatchRestorePostResponse_results

        fields: dict[str, Callable[[Any], None]] = {
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(SheetsBatchRestorePostResponse_errors)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(SheetsBatchRestorePostResponse_results)),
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
    

