from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ExportsPostRequestBody_options_standardMarkups(Parsable):
    """
    The options for which standard markups and associated links to export.No markups or links will be exported if all options are set to ``false``.
    """
    # ``true``: Include with each exported file the supported type reference links added to its markups. Supported links are links to Sheets, Files, RFIs, Forms, Submittals, and Assets.``false``: (Default) Export files without any reference links.Note that this parameter will be treated as ``false`` if the values of ``includePublishedMarkups`` and ``includeUnpublishedMarkups`` are both ``false``.
    include_markup_links: Optional[bool] = None
    # ``true``: (Default) Include all published standard markups in the exported files. Note that published markups are visible to all project members.``false``: Export files without including any published standard markups.
    include_published_markups: Optional[bool] = None
    # ``true``: (Default) Include in the exported files all standard markups that are only visible to their creators.``false``: Export files without including unpublished markups.
    include_unpublished_markups: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ExportsPostRequestBody_options_standardMarkups:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ExportsPostRequestBody_options_standardMarkups
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ExportsPostRequestBody_options_standardMarkups()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "includeMarkupLinks": lambda n : setattr(self, 'include_markup_links', n.get_bool_value()),
            "includePublishedMarkups": lambda n : setattr(self, 'include_published_markups', n.get_bool_value()),
            "includeUnpublishedMarkups": lambda n : setattr(self, 'include_unpublished_markups', n.get_bool_value()),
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
        writer.write_bool_value("includeMarkupLinks", self.include_markup_links)
        writer.write_bool_value("includePublishedMarkups", self.include_published_markups)
        writer.write_bool_value("includeUnpublishedMarkups", self.include_unpublished_markups)
    

