from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .values_batch_update.values_batch_update_request_builder import ValuesBatchUpdateRequestBuilder

class WithFormItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/forms/v1/projects/{projectId}/forms/{formId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithFormItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/forms/v1/projects/{projectId}/forms/{formId}", path_parameters)
    
    @property
    def values_batch_update(self) -> ValuesBatchUpdateRequestBuilder:
        """
        The valuesBatchUpdate property
        """
        from .values_batch_update.values_batch_update_request_builder import ValuesBatchUpdateRequestBuilder

        return ValuesBatchUpdateRequestBuilder(self.request_adapter, self.path_parameters)
    

