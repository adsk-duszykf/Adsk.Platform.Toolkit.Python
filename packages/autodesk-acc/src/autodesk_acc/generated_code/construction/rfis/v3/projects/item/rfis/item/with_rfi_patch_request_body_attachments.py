from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .with_rfi_patch_request_body_attachments_attachment_type import WithRfiPatchRequestBody_attachments_attachmentType

@dataclass
class WithRfiPatchRequestBody_attachments(Parsable):
    # Indicates that this attachment is part of the final official response. Will always be ``rfiOfficialResponse``.
    attachment_type: Optional[WithRfiPatchRequestBody_attachments_attachmentType] = None
    # The name shown for the attachment in the UI. If omitted, the UI displays the ``fileName``.
    display_name: Optional[str] = None
    # The name of the file, including its extension.
    file_name: Optional[str] = None
    # The ID (URN) of the attachment in ACC Docs.Attachments are stored in the project's virtual folder.To upload the attachment, see the `Upload Attachments to RFIs tutorial <LINK_TO_TUTORIAL>`_.
    storage_urn: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithRfiPatchRequestBody_attachments:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithRfiPatchRequestBody_attachments
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithRfiPatchRequestBody_attachments()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_rfi_patch_request_body_attachments_attachment_type import WithRfiPatchRequestBody_attachments_attachmentType

        from .with_rfi_patch_request_body_attachments_attachment_type import WithRfiPatchRequestBody_attachments_attachmentType

        fields: dict[str, Callable[[Any], None]] = {
            "attachmentType": lambda n : setattr(self, 'attachment_type', n.get_enum_value(WithRfiPatchRequestBody_attachments_attachmentType)),
            "displayName": lambda n : setattr(self, 'display_name', n.get_str_value()),
            "fileName": lambda n : setattr(self, 'file_name', n.get_str_value()),
            "storageUrn": lambda n : setattr(self, 'storage_urn', n.get_str_value()),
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
        writer.write_enum_value("attachmentType", self.attachment_type)
        writer.write_str_value("displayName", self.display_name)
        writer.write_str_value("fileName", self.file_name)
        writer.write_str_value("storageUrn", self.storage_urn)
    

