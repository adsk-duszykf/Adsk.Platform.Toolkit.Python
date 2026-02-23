from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .custom_attributes.custom_attributes_request_builder import CustomAttributesRequestBuilder
    from .status_step_set.status_step_set_request_builder import StatusStepSetRequestBuilder

class WithCategoryItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/assets/v1/projects/{projectId}/categories/{categoryId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCategoryItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/assets/v1/projects/{projectId}/categories/{categoryId}", path_parameters)
    
    @property
    def custom_attributes(self) -> CustomAttributesRequestBuilder:
        """
        The customAttributes property
        """
        from .custom_attributes.custom_attributes_request_builder import CustomAttributesRequestBuilder

        return CustomAttributesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def status_step_set(self) -> StatusStepSetRequestBuilder:
        """
        The statusStepSet property
        """
        from .status_step_set.status_step_set_request_builder import StatusStepSetRequestBuilder

        return StatusStepSetRequestBuilder(self.request_adapter, self.path_parameters)
    

