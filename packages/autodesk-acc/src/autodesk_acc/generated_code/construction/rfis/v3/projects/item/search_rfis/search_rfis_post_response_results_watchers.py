from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .search_rfis_post_response_results_watchers_type import SearchRfisPostResponse_results_watchers_type

@dataclass
class SearchRfisPostResponse_results_watchers(Parsable):
    # The Autodesk ID of the assigned user.To find details about the user, call `GET users </en/docs/acc/v1/reference/http/admin-projectsprojectId-users-GET>`_.To retrieve the list of available assignees, call `GET rfi-types </en/docs/acc/v1/reference/http/rfis-rfi-types-GET>`_ and check the ``manager`` and ``projectReviewer`` fields.
    id: Optional[str] = None
    # The type of watcher.Possible values: ``user``, ``role``, ``company``
    type: Optional[SearchRfisPostResponse_results_watchers_type] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SearchRfisPostResponse_results_watchers:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SearchRfisPostResponse_results_watchers
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SearchRfisPostResponse_results_watchers()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .search_rfis_post_response_results_watchers_type import SearchRfisPostResponse_results_watchers_type

        from .search_rfis_post_response_results_watchers_type import SearchRfisPostResponse_results_watchers_type

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(SearchRfisPostResponse_results_watchers_type)),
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
        writer.write_str_value("id", self.id)
        writer.write_enum_value("type", self.type)
    

