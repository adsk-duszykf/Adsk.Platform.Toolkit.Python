from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ProjectsPostRequestBody_template_options_field(Parsable):
    """
    Project template options specific to classic field.
    """
    # Indicates whether to include company data when copying from the project template.- ``true``: Include company data.- ``false``: Exclude company data.
    include_companies: Optional[bool] = None
    # Indicates whether to include location data when copying from the project template.- ``true``: Include location data.- ``false``: Exclude location data.
    include_locations: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProjectsPostRequestBody_template_options_field:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProjectsPostRequestBody_template_options_field
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProjectsPostRequestBody_template_options_field()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "includeCompanies": lambda n : setattr(self, 'include_companies', n.get_bool_value()),
            "includeLocations": lambda n : setattr(self, 'include_locations', n.get_bool_value()),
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
        writer.write_bool_value("includeCompanies", self.include_companies)
        writer.write_bool_value("includeLocations", self.include_locations)
    

