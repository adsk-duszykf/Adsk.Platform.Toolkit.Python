from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .submittals_summary_get_response_submittal_groups import SubmittalsSummaryGetResponse_submittalGroups

@dataclass
class SubmittalsSummaryGetResponse(Parsable):
    # A list of submittal groups.
    submittal_groups: Optional[list[SubmittalsSummaryGetResponse_submittalGroups]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubmittalsSummaryGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubmittalsSummaryGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubmittalsSummaryGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .submittals_summary_get_response_submittal_groups import SubmittalsSummaryGetResponse_submittalGroups

        from .submittals_summary_get_response_submittal_groups import SubmittalsSummaryGetResponse_submittalGroups

        fields: dict[str, Callable[[Any], None]] = {
            "submittalGroups": lambda n : setattr(self, 'submittal_groups', n.get_collection_of_object_values(SubmittalsSummaryGetResponse_submittalGroups)),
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
        writer.write_collection_of_object_values("submittalGroups", self.submittal_groups)
    

