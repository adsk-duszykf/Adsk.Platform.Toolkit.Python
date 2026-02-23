from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class PackagesGetResponse_results_versionType(Parsable):
    """
    The version type of the package.Possible values:- ``FIXED`` – The files in the package remain fixed at the selected versions.- ``CURRENT`` – The files in the package automatically update to the latest current versions.- ``CHANGING`` – The package is temporarily changing from one version type to another. This state usually lasts only a few seconds and cannot be used as a filter.For more details, see the `Change Package Version Type <https://help.autodesk.com/view/BUILD/ENU/?guid=View_Manage_Packages#change-package-version-type>`_ documentation.
    """
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PackagesGetResponse_results_versionType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PackagesGetResponse_results_versionType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PackagesGetResponse_results_versionType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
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
    

