from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .custom_attributes_batch_update.custom_attributes_batch_update_request_builder import CustomAttributesBatchUpdateRequestBuilder

class WithVersion_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bim360/docs/v1/projects/{project-id}/versions/{version_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithVersion_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bim360/docs/v1/projects/{project%2Did}/versions/{version_id}", path_parameters)
    
    @property
    def custom_attributes_batch_update(self) -> CustomAttributesBatchUpdateRequestBuilder:
        """
        The customAttributesBatchUpdate property
        """
        from .custom_attributes_batch_update.custom_attributes_batch_update_request_builder import CustomAttributesBatchUpdateRequestBuilder

        return CustomAttributesBatchUpdateRequestBuilder(self.request_adapter, self.path_parameters)
    

