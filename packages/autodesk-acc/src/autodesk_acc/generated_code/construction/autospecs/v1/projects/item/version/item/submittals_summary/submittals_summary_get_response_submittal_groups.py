from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .submittals_summary_get_response_submittal_groups_submittal_group import SubmittalsSummaryGetResponse_submittalGroups_submittalGroup
    from .submittals_summary_get_response_submittal_groups_submittal_group_types import SubmittalsSummaryGetResponse_submittalGroups_submittalGroupTypes

@dataclass
class SubmittalsSummaryGetResponse_submittalGroups(Parsable):
    # The submittal group associated with the submittal. This is equivalent to the *Submittal group* column in the UI.Possible values: ``ACTION AND INFORMATIONAL``, ``CLOSEOUT SUBMITTALS``, ``FIELD QUALITY CONTROL``, ``Mockups``, ``QUALITY ASSURANCE``, ``Tests And Inspections``, ``DIVISION 01 REQUIREMENTS``
    submittal_group: Optional[SubmittalsSummaryGetResponse_submittalGroups_submittalGroup] = None
    # A list of submittal group types.
    submittal_group_types: Optional[list[SubmittalsSummaryGetResponse_submittalGroups_submittalGroupTypes]] = None
    # The number of submittals in the submittal group.
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubmittalsSummaryGetResponse_submittalGroups:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubmittalsSummaryGetResponse_submittalGroups
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubmittalsSummaryGetResponse_submittalGroups()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .submittals_summary_get_response_submittal_groups_submittal_group import SubmittalsSummaryGetResponse_submittalGroups_submittalGroup
        from .submittals_summary_get_response_submittal_groups_submittal_group_types import SubmittalsSummaryGetResponse_submittalGroups_submittalGroupTypes

        from .submittals_summary_get_response_submittal_groups_submittal_group import SubmittalsSummaryGetResponse_submittalGroups_submittalGroup
        from .submittals_summary_get_response_submittal_groups_submittal_group_types import SubmittalsSummaryGetResponse_submittalGroups_submittalGroupTypes

        fields: dict[str, Callable[[Any], None]] = {
            "submittalGroup": lambda n : setattr(self, 'submittal_group', n.get_enum_value(SubmittalsSummaryGetResponse_submittalGroups_submittalGroup)),
            "submittalGroupTypes": lambda n : setattr(self, 'submittal_group_types', n.get_collection_of_object_values(SubmittalsSummaryGetResponse_submittalGroups_submittalGroupTypes)),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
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
        writer.write_enum_value("submittalGroup", self.submittal_group)
        writer.write_collection_of_object_values("submittalGroupTypes", self.submittal_group_types)
        writer.write_int_value("total", self.total)
    

