from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .diffs.diffs_request_builder import DiffsRequestBuilder
    from .diffs_batch_status.diffs_batch_status_request_builder import DiffsBatchStatusRequestBuilder
    from .indexes.indexes_request_builder import IndexesRequestBuilder
    from .indexes_batch_status.indexes_batch_status_request_builder import IndexesBatchStatusRequestBuilder

class WithProjectItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/index/v2/projects/{projectId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithProjectItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/index/v2/projects/{projectId}", path_parameters)
    
    @property
    def diffs(self) -> DiffsRequestBuilder:
        """
        The diffs property
        """
        from .diffs.diffs_request_builder import DiffsRequestBuilder

        return DiffsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def diffs_batch_status(self) -> DiffsBatchStatusRequestBuilder:
        """
        The diffsBatchStatus property
        """
        from .diffs_batch_status.diffs_batch_status_request_builder import DiffsBatchStatusRequestBuilder

        return DiffsBatchStatusRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def indexes(self) -> IndexesRequestBuilder:
        """
        The indexes property
        """
        from .indexes.indexes_request_builder import IndexesRequestBuilder

        return IndexesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def indexes_batch_status(self) -> IndexesBatchStatusRequestBuilder:
        """
        The indexesBatchStatus property
        """
        from .indexes_batch_status.indexes_batch_status_request_builder import IndexesBatchStatusRequestBuilder

        return IndexesBatchStatusRequestBuilder(self.request_adapter, self.path_parameters)
    

