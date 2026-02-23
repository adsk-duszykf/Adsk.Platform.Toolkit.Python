from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .assets_batch_patch_patch_response_asterisk import AssetsBatchPatchPatchResponse_Asterisk

@dataclass
class AssetsBatchPatchPatchResponse(Parsable):
    # The response is a set of key:value pairs. The key is the asset ID of the asset that was revised. Thevalue is the fully revised asset.
    asterisk: Optional[AssetsBatchPatchPatchResponse_Asterisk] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AssetsBatchPatchPatchResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AssetsBatchPatchPatchResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AssetsBatchPatchPatchResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .assets_batch_patch_patch_response_asterisk import AssetsBatchPatchPatchResponse_Asterisk

        from .assets_batch_patch_patch_response_asterisk import AssetsBatchPatchPatchResponse_Asterisk

        fields: dict[str, Callable[[Any], None]] = {
            "*": lambda n : setattr(self, 'asterisk', n.get_object_value(AssetsBatchPatchPatchResponse_Asterisk)),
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
        writer.write_object_value("*", self.asterisk)
    

