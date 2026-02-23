from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class SheetsBatchGetPostResponse_results_versionSet(Parsable):
    """
    Basic version set data. For a complete collection of version set data, call `GET version-sets </en/docs/acc/v1/reference/http/sheets-version-sets-GET/>`_.
    """
    # - ``true`` if the version set has been deleted.- ``false`` if the version set has not been deleted.
    deleted: Optional[bool] = None
    # The ID of the version set.
    id: Optional[UUID] = None
    # The issuance date of the version set in ISO-8601 format (YYYY-MM-DD).
    issuance_date: Optional[datetime.datetime] = None
    # The name of the version set.Max length: 255
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SheetsBatchGetPostResponse_results_versionSet:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SheetsBatchGetPostResponse_results_versionSet
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SheetsBatchGetPostResponse_results_versionSet()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "deleted": lambda n : setattr(self, 'deleted', n.get_bool_value()),
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "issuanceDate": lambda n : setattr(self, 'issuance_date', n.get_datetime_value()),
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
        writer.write_bool_value("deleted", self.deleted)
        writer.write_uuid_value("id", self.id)
        writer.write_datetime_value("issuanceDate", self.issuance_date)
        writer.write_str_value("name", self.name)
    

