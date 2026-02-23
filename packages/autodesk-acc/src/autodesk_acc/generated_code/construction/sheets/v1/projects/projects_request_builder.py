from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .item.with_project_item_request_builder import WithProjectItemRequestBuilder

class ProjectsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/sheets/v1/projects
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ProjectsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/sheets/v1/projects", path_parameters)
    
    def by_project_id(self,project_id: UUID) -> WithProjectItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.sheets.v1.projects.item collection
        param project_id: The ID of the project. Use the `Data Management API </en/docs/data/v2/developers_guide/overview/>`_ to retrieve the project ID. For more information, see the `Retrieve a Project ID tutorial </en/docs/acc/v1/tutorials/getting-started/retrieve-account-and-project-id/>`_. You can use a project ID either with a “b.” prefix or without a “b.” prefix. For instance, a project ID of ``b.a4be0c34a-4ab7`` can also be referred to as ``a4be0c34a-4ab7``.
        Returns: WithProjectItemRequestBuilder
        """
        if project_id is None:
            raise TypeError("project_id cannot be null.")
        from .item.with_project_item_request_builder import WithProjectItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["projectId"] = project_id
        return WithProjectItemRequestBuilder(self.request_adapter, url_tpl_params)
    

