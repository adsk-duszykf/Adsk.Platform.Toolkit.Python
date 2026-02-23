from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .with_item_id_transition_post_response_permitted_actions_transitions_state_from import WithItemIdTransitionPostResponse_permittedActions_transitions_stateFrom
    from .with_item_id_transition_post_response_permitted_actions_transitions_state_to import WithItemIdTransitionPostResponse_permittedActions_transitions_stateTo

@dataclass
class WithItemIdTransitionPostResponse_permittedActions_transitions(Parsable):
    # Not relevant
    action_id: Optional[str] = None
    # The ID of the transition in the format ``from-state::to-state``. For example, ``create::mgr-1``, ``mgr-1::mgr-2``, ``rev::void``.
    id: Optional[str] = None
    # A list of required fields for the transition. For example, [``responseId``].
    mandatory_fields: Optional[list[str]] = None
    # The descriptive name of the transition. For example, ``Create``, ``Send to Manager``, ``Send to void``.
    name: Optional[str] = None
    # The starting state of the transition, representing the current position of the submittal item in the workflow.
    state_from: Optional[WithItemIdTransitionPostResponse_permittedActions_transitions_stateFrom] = None
    # The target state of the transition, indicating the next position of the submittal item in the workflow.
    state_to: Optional[WithItemIdTransitionPostResponse_permittedActions_transitions_stateTo] = None
    # Fields that are used in the transition. For example, [``subcontractor``, ``subcontractorType``, ``watchers``, ``responseId``].
    transition_fields: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithItemIdTransitionPostResponse_permittedActions_transitions:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithItemIdTransitionPostResponse_permittedActions_transitions
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithItemIdTransitionPostResponse_permittedActions_transitions()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_item_id_transition_post_response_permitted_actions_transitions_state_from import WithItemIdTransitionPostResponse_permittedActions_transitions_stateFrom
        from .with_item_id_transition_post_response_permitted_actions_transitions_state_to import WithItemIdTransitionPostResponse_permittedActions_transitions_stateTo

        from .with_item_id_transition_post_response_permitted_actions_transitions_state_from import WithItemIdTransitionPostResponse_permittedActions_transitions_stateFrom
        from .with_item_id_transition_post_response_permitted_actions_transitions_state_to import WithItemIdTransitionPostResponse_permittedActions_transitions_stateTo

        fields: dict[str, Callable[[Any], None]] = {
            "actionId": lambda n : setattr(self, 'action_id', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "mandatoryFields": lambda n : setattr(self, 'mandatory_fields', n.get_collection_of_primitive_values(str)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "stateFrom": lambda n : setattr(self, 'state_from', n.get_object_value(WithItemIdTransitionPostResponse_permittedActions_transitions_stateFrom)),
            "stateTo": lambda n : setattr(self, 'state_to', n.get_object_value(WithItemIdTransitionPostResponse_permittedActions_transitions_stateTo)),
            "transitionFields": lambda n : setattr(self, 'transition_fields', n.get_collection_of_primitive_values(str)),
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
        writer.write_str_value("actionId", self.action_id)
        writer.write_str_value("id", self.id)
        writer.write_collection_of_primitive_values("mandatoryFields", self.mandatory_fields)
        writer.write_str_value("name", self.name)
        writer.write_object_value("stateFrom", self.state_from)
        writer.write_object_value("stateTo", self.state_to)
        writer.write_collection_of_primitive_values("transitionFields", self.transition_fields)
    

