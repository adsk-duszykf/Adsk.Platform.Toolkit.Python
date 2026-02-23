from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .with_form_patch_request_body_assignee_type import WithFormPatchRequestBody_assigneeType
    from .with_form_patch_request_body_status import WithFormPatchRequestBody_status

@dataclass
class WithFormPatchRequestBody(Parsable):
    # The unique identifier of the company, role, or user the form is assigned to. Note that the assignee must be a contributor of the template.
    assignee_id: Optional[str] = None
    # Type of entity the form is assigned to.Possible values: ``company``, ``role``, ``user``
    assignee_type: Optional[WithFormPatchRequestBody_assigneeType] = None
    # Text for the form's description field.Max length: 8000
    description: Optional[str] = None
    # Date the form pertains to, must be after 1950-01-01.
    form_date: Optional[str] = None
    # Location identifier associated with the form. For more information about the location, see `GET nodes </en/docs/acc/v1/reference/http/locations-nodes-GET/>`_.
    location_id: Optional[UUID] = None
    # The name of the form instance. If the specified value is ``null`` or empty, it defaults to the form's template name.Max length: 100
    name: Optional[str] = None
    # Text for the form's notes section.Max length: 8000
    notes: Optional[str] = None
    # New status for the form.````draft```` (in progress) forms may be edited.````inReview```` forms may not be edited but may be approved by the form reviewers.````submitted```` forms are closed and no longer editable.````archived```` forms are not editable and hidden in the uiPossible values: ``draft``, ``discarded``, ``submitted``, ``archived``, ``in_review``
    status: Optional[WithFormPatchRequestBody_status] = None
    # Signature of the reviewer who is submitting the form (should be included when submitting an ``inReview`` form) as a base64 encoded SVG.Note: the SVG will be sanitized: tags and attributes are limited to the basics (<path>, <g>, <polyline>, etc) needed to represent a signature.
    submitter_signature: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithFormPatchRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithFormPatchRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithFormPatchRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_form_patch_request_body_assignee_type import WithFormPatchRequestBody_assigneeType
        from .with_form_patch_request_body_status import WithFormPatchRequestBody_status

        from .with_form_patch_request_body_assignee_type import WithFormPatchRequestBody_assigneeType
        from .with_form_patch_request_body_status import WithFormPatchRequestBody_status

        fields: dict[str, Callable[[Any], None]] = {
            "assigneeId": lambda n : setattr(self, 'assignee_id', n.get_str_value()),
            "assigneeType": lambda n : setattr(self, 'assignee_type', n.get_enum_value(WithFormPatchRequestBody_assigneeType)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "formDate": lambda n : setattr(self, 'form_date', n.get_str_value()),
            "locationId": lambda n : setattr(self, 'location_id', n.get_uuid_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "notes": lambda n : setattr(self, 'notes', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(WithFormPatchRequestBody_status)),
            "submitterSignature": lambda n : setattr(self, 'submitter_signature', n.get_str_value()),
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
        writer.write_str_value("assigneeId", self.assignee_id)
        writer.write_enum_value("assigneeType", self.assignee_type)
        writer.write_str_value("description", self.description)
        writer.write_str_value("formDate", self.form_date)
        writer.write_uuid_value("locationId", self.location_id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("notes", self.notes)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("submitterSignature", self.submitter_signature)
    

