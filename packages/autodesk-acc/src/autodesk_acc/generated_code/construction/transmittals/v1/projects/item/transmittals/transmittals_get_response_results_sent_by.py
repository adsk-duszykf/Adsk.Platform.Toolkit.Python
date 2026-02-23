from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class TransmittalsGetResponse_results_sentBy(Parsable):
    """
    Information about the user who created and sent the transmittal.
    """
    # The Autodesk ID of the transmittal creator.
    autodesk_id: Optional[str] = None
    # The Autodesk ID of the creator’s company at the time the transmittal was created.
    company_autodesk_id: Optional[str] = None
    # The name of the creator’s company at the time the transmittal was created.
    company_name: Optional[str] = None
    # The email of the transmittal creator.
    email: Optional[str] = None
    # The full name of the transmittal creator.
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TransmittalsGetResponse_results_sentBy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TransmittalsGetResponse_results_sentBy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TransmittalsGetResponse_results_sentBy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "autodeskId": lambda n : setattr(self, 'autodesk_id', n.get_str_value()),
            "companyAutodeskId": lambda n : setattr(self, 'company_autodesk_id', n.get_str_value()),
            "companyName": lambda n : setattr(self, 'company_name', n.get_str_value()),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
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
        writer.write_str_value("email", self.email)
        writer.write_str_value("name", self.name)
    

