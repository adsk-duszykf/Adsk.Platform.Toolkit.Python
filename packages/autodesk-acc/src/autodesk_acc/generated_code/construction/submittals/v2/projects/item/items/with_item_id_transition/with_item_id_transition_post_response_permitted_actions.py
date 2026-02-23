from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .with_item_id_transition_post_response_permitted_actions_fields import WithItemIdTransitionPostResponse_permittedActions_fields
    from .with_item_id_transition_post_response_permitted_actions_transitions import WithItemIdTransitionPostResponse_permittedActions_transitions

@dataclass
class WithItemIdTransitionPostResponse_permittedActions(Parsable):
    # A list of field names for which values must be provided when performing the action. An empty array indicates no specific set of values.
    fields: Optional[WithItemIdTransitionPostResponse_permittedActions_fields] = None
    # The ID of the action in the format ``type_of_object::action``. For example, ``Item::retrieve``.
    id: Optional[str] = None
    # Lists the fields that are required when updating a submittal item.The required fields depend on the action being performed, the item's current state, and the user’s role.For example:To transition the state of a submittal item, ``stateId`` and ``responseId`` are required.To reassign the manager, ``manager`` and ``managerType`` are required.To modify the spec section, ``specId`` is required.
    mandatory_fields: Optional[list[str]] = None
    # The list of possible state transitions for a submittal item within the review workflow.
    transitions: Optional[list[WithItemIdTransitionPostResponse_permittedActions_transitions]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithItemIdTransitionPostResponse_permittedActions:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithItemIdTransitionPostResponse_permittedActions
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithItemIdTransitionPostResponse_permittedActions()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_item_id_transition_post_response_permitted_actions_fields import WithItemIdTransitionPostResponse_permittedActions_fields
        from .with_item_id_transition_post_response_permitted_actions_transitions import WithItemIdTransitionPostResponse_permittedActions_transitions

        from .with_item_id_transition_post_response_permitted_actions_fields import WithItemIdTransitionPostResponse_permittedActions_fields
        from .with_item_id_transition_post_response_permitted_actions_transitions import WithItemIdTransitionPostResponse_permittedActions_transitions

        fields: dict[str, Callable[[Any], None]] = {
            "fields": lambda n : setattr(self, 'fields', n.get_object_value(WithItemIdTransitionPostResponse_permittedActions_fields)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "mandatoryFields": lambda n : setattr(self, 'mandatory_fields', n.get_collection_of_primitive_values(str)),
            "transitions": lambda n : setattr(self, 'transitions', n.get_collection_of_object_values(WithItemIdTransitionPostResponse_permittedActions_transitions)),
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
        writer.write_object_value("fields", self.fields)
        writer.write_str_value("id", self.id)
        writer.write_collection_of_primitive_values("mandatoryFields", self.mandatory_fields)
        writer.write_collection_of_object_values("transitions", self.transitions)
    

