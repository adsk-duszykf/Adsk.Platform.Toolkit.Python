from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .with_response_patch_response_response_attachments_attachments import WithResponsePatchResponse_responseAttachments_attachments

@dataclass
class WithResponsePatchResponse_responseAttachments(Parsable):
    # The list of attachments included in the response.
    attachments: Optional[list[WithResponsePatchResponse_responseAttachments_attachments]] = None
    # Not relevant
    sync_token: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithResponsePatchResponse_responseAttachments:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithResponsePatchResponse_responseAttachments
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithResponsePatchResponse_responseAttachments()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_response_patch_response_response_attachments_attachments import WithResponsePatchResponse_responseAttachments_attachments

        from .with_response_patch_response_response_attachments_attachments import WithResponsePatchResponse_responseAttachments_attachments

        fields: dict[str, Callable[[Any], None]] = {
            "attachments": lambda n : setattr(self, 'attachments', n.get_collection_of_object_values(WithResponsePatchResponse_responseAttachments_attachments)),
            "syncToken": lambda n : setattr(self, 'sync_token', n.get_str_value()),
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
        writer.write_collection_of_object_values("attachments", self.attachments)
        writer.write_str_value("syncToken", self.sync_token)
    

