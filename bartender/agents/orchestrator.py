# Copyright 2025 Google LLC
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

"""Master Bartender Orchestrator Agent."""

import os
from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools import FunctionTool
from ..prompts import get_orchestrator_instructions
from ..callbacks import (
    validate_orchestrator_params,
    log_agent_execution,
    log_tool_execution,
)
from ..tools.datetime_tool import get_current_time
from .vision_analyzer import create_vision_analyzer
from .inspiration_search import create_inspiration_search_agent
from .mixologist import create_mixologist_agent
from .calculator import create_calculator_agent


def create_orchestrator_agent() -> Agent:
    """Create the Master Bartender Orchestrator agent.

    This is the main agent that coordinates all specialized bartender agents
    to create perfect cocktails based on user requests.

    Returns:
        Agent: Configured Master Bartender Orchestrator agent
    """
    # Create all specialized agents
    vision_analyzer = create_vision_analyzer()
    inspiration_search = create_inspiration_search_agent()
    mixologist = create_mixologist_agent()
    calculator = create_calculator_agent()

    # Wrap agents as tools for the orchestrator
    vision_tool = AgentTool(agent=vision_analyzer)
    inspiration_tool = AgentTool(agent=inspiration_search)
    mixologist_tool = AgentTool(agent=mixologist)
    calculator_tool = AgentTool(agent=calculator)

    # Create datetime tool
    time_tool = FunctionTool(func=get_current_time)

    return Agent(
        name="master_bartender_orchestrator",
        model=os.environ.get("ORCHESTRATOR_MODEL", "gemini-2.5-flash"),
        description="Master Bartender Orchestrator coordinating specialized cocktail agents",
        instruction=get_orchestrator_instructions(),
        tools=[
            vision_tool,
            inspiration_tool,
            mixologist_tool,
            calculator_tool,
            time_tool,
        ],
        before_tool_callback=validate_orchestrator_params,
        after_agent_callback=log_agent_execution,
        after_tool_callback=log_tool_execution,
    )
