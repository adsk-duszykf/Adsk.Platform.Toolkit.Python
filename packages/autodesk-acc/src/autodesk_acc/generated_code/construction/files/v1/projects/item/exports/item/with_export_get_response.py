from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .with_export_get_response_result import WithExportGetResponse_result

@dataclass
class WithExportGetResponse(Parsable):
    # The ID of the PDF export job.
    id: Optional[UUID] = None
    # The result of a completed export job:- If the exporting job's ``status`` value is ``successful``, the downloadable signed url will be included in the ``result.output`` object- If the exporting job's ``status`` value is ``failed`` (e.g. the files have been deleted), the ``result.error`` object will be present with details.- If the exporting job's ``status`` value is ``partialSuccess`` (e.g. when some dwg/rvt files do not contain any exportable views or sheets), the ``result.output.failedFiles`` object will be present with file urn and reason.
    result: Optional[list[WithExportGetResponse_result]] = None
    # The status of the PDF export job.
    status: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithExportGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithExportGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithExportGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_export_get_response_result import WithExportGetResponse_result

        from .with_export_get_response_result import WithExportGetResponse_result

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "result": lambda n : setattr(self, 'result', n.get_collection_of_object_values(WithExportGetResponse_result)),
            "status": lambda n : setattr(self, 'status', n.get_str_value()),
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
        writer.write_uuid_value("id", self.id)
        writer.write_collection_of_object_values("result", self.result)
        writer.write_str_value("status", self.status)
    

