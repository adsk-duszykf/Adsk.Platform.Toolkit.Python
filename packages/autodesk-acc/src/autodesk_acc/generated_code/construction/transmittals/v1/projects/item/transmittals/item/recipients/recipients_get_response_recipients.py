from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class RecipientsGetResponse_recipients(Parsable):
    # The Autodesk ID of the recipient.
    autodesk_id: Optional[str] = None
    # The Autodesk ID of the recipient’s company at the time the transmittal was issued.
    company_autodesk_id: Optional[str] = None
    # The name of the recipient’s company at the time the transmittal was issued.
    company_name: Optional[str] = None
    # The date and time when the recipient first downloaded the transmittal (ISO 8601 format).
    downloaded_at: Optional[datetime.datetime] = None
    # The recipients email address.
    email: Optional[str] = None
    # The recipient's name.
    name: Optional[str] = None
    # The date and time when the recipient received the transmittal (ISO 8601 format).
    received_at: Optional[datetime.datetime] = None
    # The date and time when the recipient first viewed the transmittal (ISO 8601 format).
    viewed_at: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RecipientsGetResponse_recipients:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RecipientsGetResponse_recipients
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RecipientsGetResponse_recipients()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "autodeskId": lambda n : setattr(self, 'autodesk_id', n.get_str_value()),
            "companyAutodeskId": lambda n : setattr(self, 'company_autodesk_id', n.get_str_value()),
            "companyName": lambda n : setattr(self, 'company_name', n.get_str_value()),
            "downloadedAt": lambda n : setattr(self, 'downloaded_at', n.get_datetime_value()),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "receivedAt": lambda n : setattr(self, 'received_at', n.get_datetime_value()),
            "viewedAt": lambda n : setattr(self, 'viewed_at', n.get_datetime_value()),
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
        writer.write_str_value("autodeskId", self.autodesk_id)
        writer.write_str_value("companyAutodeskId", self.company_autodesk_id)
        writer.write_str_value("companyName", self.company_name)
        writer.write_datetime_value("downloadedAt", self.downloaded_at)
        writer.write_str_value("email", self.email)
        writer.write_str_value("name", self.name)
        writer.write_datetime_value("receivedAt", self.received_at)
        writer.write_datetime_value("viewedAt", self.viewed_at)
    

