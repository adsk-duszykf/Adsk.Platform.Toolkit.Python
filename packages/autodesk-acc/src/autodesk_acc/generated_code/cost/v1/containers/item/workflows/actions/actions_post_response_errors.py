from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .actions_post_response_errors_errors import ActionsPostResponse_errors_errors

@dataclass
class ActionsPostResponse_errors(Parsable):
    # Detailed description of the error.
    detail: Optional[str] = None
    # List of field validation errors.
    errors: Optional[list[ActionsPostResponse_errors_errors]] = None
    # BIM 360 Cost Management defined error code for the error.
    status: Optional[int] = None
    # Title of the error.
    title: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ActionsPostResponse_errors:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ActionsPostResponse_errors
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ActionsPostResponse_errors()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .actions_post_response_errors_errors import ActionsPostResponse_errors_errors

        from .actions_post_response_errors_errors import ActionsPostResponse_errors_errors

        fields: dict[str, Callable[[Any], None]] = {
            "detail": lambda n : setattr(self, 'detail', n.get_str_value()),
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(ActionsPostResponse_errors_errors)),
            "status": lambda n : setattr(self, 'status', n.get_int_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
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
        writer.write_str_value("detail", self.detail)
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_int_value("status", self.status)
        writer.write_str_value("title", self.title)
    

