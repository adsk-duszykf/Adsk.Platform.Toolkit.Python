from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .classification_systems_post_request_body_classifications import ClassificationSystemsPostRequestBody_classifications
    from .classification_systems_post_request_body_type import ClassificationSystemsPostRequestBody_type

@dataclass
class ClassificationSystemsPostRequestBody(Parsable):
    # The classification hierarchy.The classification hierarchy is configured as a JSON array in the payload, created from a spreadsheet file.Max size: ``30000``.For more details, see the `ACC Configure Takeoff Settings <https://help.autodesk.com/view/TAKEOFF/ENU/?guid=Configure_Takeoff_Settings>`_ help documentation.
    classifications: Optional[list[ClassificationSystemsPostRequestBody_classifications]] = None
    # The classification system name.Max length: 200
    name: Optional[str] = None
    # The type of classification system.Possible values: ``CLASSIFICATION_SYSTEM_1``, ``CLASSIFICATION_SYSTEM_2``.See the `Help documentation <https://help.autodesk.com/view/TAKEOFF/ENU/?guid=Configure_Takeoff_Settings>`_ for more details about the classification systems.
    type: Optional[ClassificationSystemsPostRequestBody_type] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassificationSystemsPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassificationSystemsPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassificationSystemsPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .classification_systems_post_request_body_classifications import ClassificationSystemsPostRequestBody_classifications
        from .classification_systems_post_request_body_type import ClassificationSystemsPostRequestBody_type

        from .classification_systems_post_request_body_classifications import ClassificationSystemsPostRequestBody_classifications
        from .classification_systems_post_request_body_type import ClassificationSystemsPostRequestBody_type

        fields: dict[str, Callable[[Any], None]] = {
            "classifications": lambda n : setattr(self, 'classifications', n.get_collection_of_object_values(ClassificationSystemsPostRequestBody_classifications)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(ClassificationSystemsPostRequestBody_type)),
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
        writer.write_collection_of_object_values("classifications", self.classifications)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("type", self.type)
    

