from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .classification_systems_get_response_results_type import ClassificationSystemsGetResponse_results_type

@dataclass
class ClassificationSystemsGetResponse_results(Parsable):
    # The classification system ID.
    id: Optional[UUID] = None
    # The classification system name.Max length: 200
    name: Optional[str] = None
    # The type of classification system.Possible values: ``CLASSIFICATION_SYSTEM_1``, ``CLASSIFICATION_SYSTEM_2``.See the `Help documentation <https://help.autodesk.com/view/TAKEOFF/ENU/?guid=Configure_Takeoff_Settings>`_ for more details about the classification systems.
    type: Optional[ClassificationSystemsGetResponse_results_type] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassificationSystemsGetResponse_results:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassificationSystemsGetResponse_results
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassificationSystemsGetResponse_results()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .classification_systems_get_response_results_type import ClassificationSystemsGetResponse_results_type

        from .classification_systems_get_response_results_type import ClassificationSystemsGetResponse_results_type

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(ClassificationSystemsGetResponse_results_type)),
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
        writer.write_uuid_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("type", self.type)
    

