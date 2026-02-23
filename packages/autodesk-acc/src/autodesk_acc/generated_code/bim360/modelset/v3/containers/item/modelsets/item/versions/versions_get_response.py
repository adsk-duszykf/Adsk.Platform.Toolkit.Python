from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .versions_get_response_model_set_versions import VersionsGetResponse_modelSetVersions
    from .versions_get_response_page import VersionsGetResponse_page

@dataclass
class VersionsGetResponse(Parsable):
    # List of model set version summaries.
    model_set_versions: Optional[list[VersionsGetResponse_modelSetVersions]] = None
    # Paging information associated with a paging response.
    page: Optional[VersionsGetResponse_page] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VersionsGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VersionsGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VersionsGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .versions_get_response_model_set_versions import VersionsGetResponse_modelSetVersions
        from .versions_get_response_page import VersionsGetResponse_page

        from .versions_get_response_model_set_versions import VersionsGetResponse_modelSetVersions
        from .versions_get_response_page import VersionsGetResponse_page

        fields: dict[str, Callable[[Any], None]] = {
            "modelSetVersions": lambda n : setattr(self, 'model_set_versions', n.get_collection_of_object_values(VersionsGetResponse_modelSetVersions)),
            "page": lambda n : setattr(self, 'page', n.get_object_value(VersionsGetResponse_page)),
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
        writer.write_collection_of_object_values("modelSetVersions", self.model_set_versions)
        writer.write_object_value("page", self.page)
    

