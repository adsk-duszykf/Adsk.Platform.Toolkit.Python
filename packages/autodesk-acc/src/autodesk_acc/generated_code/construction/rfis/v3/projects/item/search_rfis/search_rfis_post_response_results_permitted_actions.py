from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class SearchRfisPostResponse_results_permittedActions(Parsable):
    """
    The list of actions that are permitted for the user.
    """
    # Not relevant
    nudge: Optional[bool] = None
    # Not relevant
    share: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SearchRfisPostResponse_results_permittedActions:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SearchRfisPostResponse_results_permittedActions
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SearchRfisPostResponse_results_permittedActions()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "nudge": lambda n : setattr(self, 'nudge', n.get_bool_value()),
            "share": lambda n : setattr(self, 'share', n.get_bool_value()),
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
        writer.write_bool_value("nudge", self.nudge)
        writer.write_bool_value("share", self.share)
    

