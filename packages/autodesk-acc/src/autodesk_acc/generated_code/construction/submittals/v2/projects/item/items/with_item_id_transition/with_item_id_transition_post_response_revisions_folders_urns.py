from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class WithItemIdTransitionPostResponse_revisionsFoldersUrns(Parsable):
    """
    An object containing URNs that represent folders associated with the revisions of the submittal item. These URNs can be used to access and identify specific folders related to submittal item revisions within the system.
    """
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithItemIdTransitionPostResponse_revisionsFoldersUrns:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithItemIdTransitionPostResponse_revisionsFoldersUrns
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithItemIdTransitionPostResponse_revisionsFoldersUrns()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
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
    

