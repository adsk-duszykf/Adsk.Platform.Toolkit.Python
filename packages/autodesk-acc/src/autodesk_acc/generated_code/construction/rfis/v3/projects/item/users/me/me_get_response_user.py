from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .me_get_response_user_role import MeGetResponse_user_role

@dataclass
class MeGetResponse_user(Parsable):
    """
    The current user’s details.
    """
    # The Autodesk ID of the user.
    id: Optional[str] = None
    # The name of the user.
    name: Optional[str] = None
    # The user’s role in the project. Possible values: ``project_user``, ``project_admin``.
    role: Optional[MeGetResponse_user_role] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MeGetResponse_user:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MeGetResponse_user
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MeGetResponse_user()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .me_get_response_user_role import MeGetResponse_user_role

        from .me_get_response_user_role import MeGetResponse_user_role

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "role": lambda n : setattr(self, 'role', n.get_enum_value(MeGetResponse_user_role)),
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
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("role", self.role)
    

