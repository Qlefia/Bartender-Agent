# Copyright 2025 Qlefia
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Inspiration Search Agent for finding cultural references and trends."""

import os
from google.adk.agents import Agent
from google.adk.tools import google_search
from ..prompts import get_inspiration_search_instructions
from ..callbacks import (
    validate_orchestrator_params,
    log_agent_execution,
    log_tool_execution,
)
from ..schemas import InspirationSearchRequest


def create_inspiration_search_agent() -> Agent:
    """Create the Inspiration Search agent.

    This agent searches the internet for cultural references, character styles,
    and current trends to inspire cocktail creation.

    Returns:
        Agent: Configured Inspiration Search agent with Google Search tool, schemas and callbacks
    """
    return Agent(
        name="inspiration_search_agent",
        model=os.environ.get("INSPIRATION_SEARCH_MODEL", "gemini-2.5-flash"),
        description="Searches for cultural references, character styles, and cocktail trends",
        instruction=get_inspiration_search_instructions(),
        tools=[google_search],  # Use Google Search for accurate, up-to-date information
        input_schema=InspirationSearchRequest,
        # No output_schema for search tools - they return unstructured text
        output_key="inspiration_results",
        before_tool_callback=validate_orchestrator_params,
        after_agent_callback=log_agent_execution,
        after_tool_callback=log_tool_execution,
    )
