from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .approval_statuses.approval_statuses_request_builder import ApprovalStatusesRequestBuilder

class WithVersionItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/reviews/v1/projects/{projectId}/versions/{versionId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithVersionItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/reviews/v1/projects/{projectId}/versions/{versionId}", path_parameters)
    
    @property
    def approval_statuses(self) -> ApprovalStatusesRequestBuilder:
        """
        The approvalStatuses property
        """
        from .approval_statuses.approval_statuses_request_builder import ApprovalStatusesRequestBuilder

        return ApprovalStatusesRequestBuilder(self.request_adapter, self.path_parameters)
    

