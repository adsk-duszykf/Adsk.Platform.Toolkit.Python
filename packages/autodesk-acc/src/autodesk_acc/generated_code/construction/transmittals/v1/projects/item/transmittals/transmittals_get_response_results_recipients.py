from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .transmittals_get_response_results_recipients_companies import TransmittalsGetResponse_results_recipients_companies
    from .transmittals_get_response_results_recipients_roles import TransmittalsGetResponse_results_recipients_roles
    from .transmittals_get_response_results_recipients_users import TransmittalsGetResponse_results_recipients_users

@dataclass
class TransmittalsGetResponse_results_recipients(Parsable):
    """
    The list of recipients included in the transmittal, grouped by user, company, and role.For more information on how to add recipients to a transmittal, see the `Create Transmittals <https://help.autodesk.com/view/BUILD/ENU/?guid=Create_Transmittal&p=DOCS>`_ documentation.
    """
    # The list of companies that were added as recipients.
    companies: Optional[list[TransmittalsGetResponse_results_recipients_companies]] = None
    # The list of project roles that were added as recipients.
    roles: Optional[list[TransmittalsGetResponse_results_recipients_roles]] = None
    # The list of individual users who were added as recipients.
    users: Optional[list[TransmittalsGetResponse_results_recipients_users]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TransmittalsGetResponse_results_recipients:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TransmittalsGetResponse_results_recipients
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TransmittalsGetResponse_results_recipients()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .transmittals_get_response_results_recipients_companies import TransmittalsGetResponse_results_recipients_companies
        from .transmittals_get_response_results_recipients_roles import TransmittalsGetResponse_results_recipients_roles
        from .transmittals_get_response_results_recipients_users import TransmittalsGetResponse_results_recipients_users

        from .transmittals_get_response_results_recipients_companies import TransmittalsGetResponse_results_recipients_companies
        from .transmittals_get_response_results_recipients_roles import TransmittalsGetResponse_results_recipients_roles
        from .transmittals_get_response_results_recipients_users import TransmittalsGetResponse_results_recipients_users

        fields: dict[str, Callable[[Any], None]] = {
            "companies": lambda n : setattr(self, 'companies', n.get_collection_of_object_values(TransmittalsGetResponse_results_recipients_companies)),
            "roles": lambda n : setattr(self, 'roles', n.get_collection_of_object_values(TransmittalsGetResponse_results_recipients_roles)),
            "users": lambda n : setattr(self, 'users', n.get_collection_of_object_values(TransmittalsGetResponse_results_recipients_users)),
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
        writer.write_collection_of_object_values("companies", self.companies)
        writer.write_collection_of_object_values("roles", self.roles)
        writer.write_collection_of_object_values("users", self.users)
    

