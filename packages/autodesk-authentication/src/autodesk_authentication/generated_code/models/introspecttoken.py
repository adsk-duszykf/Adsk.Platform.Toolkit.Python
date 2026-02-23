from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class Introspecttoken(Parsable):
    """
    The response body for the introspection of access token.
    """
    # The active property
    active: Optional[bool] = None
    # The client_id property
    client_id: Optional[str] = None
    # The exp property
    exp: Optional[int] = None
    # The scope property
    scope: Optional[str] = None
    # The userid property
    userid: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Introspecttoken:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Introspecttoken
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Introspecttoken()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "active": lambda n : setattr(self, 'active', n.get_bool_value()),
            "client_id": lambda n : setattr(self, 'client_id', n.get_str_value()),
            "exp": lambda n : setattr(self, 'exp', n.get_int_value()),
            "scope": lambda n : setattr(self, 'scope', n.get_str_value()),
            "userid": lambda n : setattr(self, 'userid', n.get_str_value()),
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
        writer.write_bool_value("active", self.active)
        writer.write_str_value("client_id", self.client_id)
        writer.write_int_value("exp", self.exp)
        writer.write_str_value("scope", self.scope)
        writer.write_str_value("userid", self.userid)
    

