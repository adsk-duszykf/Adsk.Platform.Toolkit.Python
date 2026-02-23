from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class LinkedFilesGetResponse_linkedFiles_pagination(Parsable):
    """
    Contains pagination details, including the number of results, starting offset, and total available results.
    """
    # The number of results returned in this response. This may be lower than the requested limit if fewer results are available.
    limit: Optional[int] = None
    # The offset value to use when requesting the next page. This field is useful for clients that build the request URL manually instead of using the ``nextUrl`` link.
    next_offset: Optional[int] = None
    # A URL for retrieving the next page of results. If this field is not included, there are no additional pages. A page may be empty but still include a ``nextUrl``, so continue paging until this field is no longer returned.
    next_url: Optional[str] = None
    # The index of the first result in the response, based on the requested offset value.
    offset: Optional[int] = None
    # The total number of linked files available for the requested published version.
    total_results: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LinkedFilesGetResponse_linkedFiles_pagination:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LinkedFilesGetResponse_linkedFiles_pagination
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LinkedFilesGetResponse_linkedFiles_pagination()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "nextOffset": lambda n : setattr(self, 'next_offset', n.get_int_value()),
            "nextUrl": lambda n : setattr(self, 'next_url', n.get_str_value()),
            "offset": lambda n : setattr(self, 'offset', n.get_int_value()),
            "totalResults": lambda n : setattr(self, 'total_results', n.get_int_value()),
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
        writer.write_int_value("limit", self.limit)
        writer.write_int_value("nextOffset", self.next_offset)
        writer.write_str_value("nextUrl", self.next_url)
        writer.write_int_value("offset", self.offset)
        writer.write_int_value("totalResults", self.total_results)
    

