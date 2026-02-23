from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .linked_files_get_response_linked_files_pagination import LinkedFilesGetResponse_linkedFiles_pagination
    from .linked_files_get_response_linked_files_results import LinkedFilesGetResponse_linkedFiles_results

@dataclass
class LinkedFilesGetResponse_linkedFiles(Parsable):
    # Contains pagination details, including the number of results, starting offset, and total available results.
    pagination: Optional[LinkedFilesGetResponse_linkedFiles_pagination] = None
    # File information about each linked model. This collection is paginated according to the limit and offset parameters.
    results: Optional[list[LinkedFilesGetResponse_linkedFiles_results]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LinkedFilesGetResponse_linkedFiles:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LinkedFilesGetResponse_linkedFiles
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LinkedFilesGetResponse_linkedFiles()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .linked_files_get_response_linked_files_pagination import LinkedFilesGetResponse_linkedFiles_pagination
        from .linked_files_get_response_linked_files_results import LinkedFilesGetResponse_linkedFiles_results

        from .linked_files_get_response_linked_files_pagination import LinkedFilesGetResponse_linkedFiles_pagination
        from .linked_files_get_response_linked_files_results import LinkedFilesGetResponse_linkedFiles_results

        fields: dict[str, Callable[[Any], None]] = {
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(LinkedFilesGetResponse_linkedFiles_pagination)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(LinkedFilesGetResponse_linkedFiles_results)),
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
    

