from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .attachments_post_request_body_association_type import AttachmentsPostRequestBody_associationType
    from .attachments_post_request_body_type import AttachmentsPostRequestBody_type

@dataclass
class AttachmentsPostRequestBody(Parsable):
    # The object ID of the item associated with the actions, such as a budget, contract, or cost item.
    association_id: Optional[UUID] = None
    # The type of item to which it is associated.Possible values: ``Budget``, ``Contract``, ``ScheduleOfValue``, ``FormInstance``, ``CostItem``, ``Payment``, ``MainContract``, ``BudgetPayment``, ``Expense``, ``CostPayment``, ``ExpenseItem``, ``PaymentItem``, ``OCO``, ``RCO``, ``SCO``, ``PCO``, ``RFQ``, ``DistributionItem``, ``BudgetTransfer``, ``Fee``
    association_type: Optional[AttachmentsPostRequestBody_associationType] = None
    # The folder ID retrieved from ``attachment-folder``.
    folder_id: Optional[UUID] = None
    # The ID of the attachment
    id: Optional[UUID] = None
    # The name of the attachment.Max length: 255
    name: Optional[str] = None
    # The documentTemplate Id to generate an attachment
    template_id: Optional[str] = None
    # The type of attachment.Possible values:``Upload``: is a locally uploaded file.``DocsFile`` is a file referenced from BIM 360 Docs.``Reference`` is a file referenced form report.``Document`` is for document generation .Max length: 64
    type: Optional[AttachmentsPostRequestBody_type] = None
    # The version URN from BIM 360 Docs after the attachment is uploaded.
    urn: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AttachmentsPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AttachmentsPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AttachmentsPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .attachments_post_request_body_association_type import AttachmentsPostRequestBody_associationType
        from .attachments_post_request_body_type import AttachmentsPostRequestBody_type

        from .attachments_post_request_body_association_type import AttachmentsPostRequestBody_associationType
        from .attachments_post_request_body_type import AttachmentsPostRequestBody_type

        fields: dict[str, Callable[[Any], None]] = {
            "associationId": lambda n : setattr(self, 'association_id', n.get_uuid_value()),
            "associationType": lambda n : setattr(self, 'association_type', n.get_enum_value(AttachmentsPostRequestBody_associationType)),
            "folderId": lambda n : setattr(self, 'folder_id', n.get_uuid_value()),
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "templateId": lambda n : setattr(self, 'template_id', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(AttachmentsPostRequestBody_type)),
            "urn": lambda n : setattr(self, 'urn', n.get_str_value()),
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
        writer.write_uuid_value("associationId", self.association_id)
        writer.write_enum_value("associationType", self.association_type)
        writer.write_uuid_value("folderId", self.folder_id)
        writer.write_uuid_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("templateId", self.template_id)
        writer.write_enum_value("type", self.type)
        writer.write_str_value("urn", self.urn)
    

