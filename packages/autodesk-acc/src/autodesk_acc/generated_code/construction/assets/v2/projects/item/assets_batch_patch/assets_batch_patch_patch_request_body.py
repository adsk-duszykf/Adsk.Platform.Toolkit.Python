from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .assets_batch_patch_patch_request_body_asterisk import AssetsBatchPatchPatchRequestBody_Asterisk

@dataclass
class AssetsBatchPatchPatchRequestBody(Parsable):
    # The request payload for updating an asset V2. The payload is a set of key:value pairs. The key is theasset ID of the asset to revise. The value is a set of one or more asset attributes to revise.Each attribute revision is itself a key:value pair. The key is the attribute name (one of the assetfields supplied in a request to `POST assets:batch-create V2 </en/docs/acc/v1/reference/http/assets-assets-batch-create-POST-v2/>`_).The value is any permissible defined value for the field as described in `POST assets:batch-create V2 </en/docs/acc/v1/reference/http/assets-assets-batch-create-POST-v2/>`_.
    asterisk: Optional[AssetsBatchPatchPatchRequestBody_Asterisk] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AssetsBatchPatchPatchRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AssetsBatchPatchPatchRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AssetsBatchPatchPatchRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .assets_batch_patch_patch_request_body_asterisk import AssetsBatchPatchPatchRequestBody_Asterisk

        from .assets_batch_patch_patch_request_body_asterisk import AssetsBatchPatchPatchRequestBody_Asterisk

        fields: dict[str, Callable[[Any], None]] = {
            "*": lambda n : setattr(self, 'asterisk', n.get_object_value(AssetsBatchPatchPatchRequestBody_Asterisk)),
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
    

