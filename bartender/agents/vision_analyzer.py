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

"""Vision Analyzer Agent for cocktail inspiration from images."""

import os
from google.adk.agents import Agent
from ..prompts import get_vision_analyzer_instructions
from ..callbacks import log_agent_execution
from ..schemas import VisionAnalysisRequest, VisionAnalysisResponse


def create_vision_analyzer() -> Agent:
    """Create the Vision Analyzer agent.

    This agent analyzes images to extract visual elements that can inspire
    cocktail creation, including colors, mood, atmosphere, and seasonal themes.

    The agent uses a vision-capable model (gemini-2.0-flash-exp) to directly
    analyze images without additional tools, as the model has built-in vision capabilities.

    Returns:
        Agent: Configured Vision Analyzer agent with vision capabilities, schemas, and callbacks
    """
    return Agent(
        name="vision_analyzer",
        model=os.environ.get("VISION_ANALYZER_MODEL", "gemini-2.0-flash-exp"),
        description="Analyzes images for cocktail inspiration, extracting colors, mood, and atmosphere",
        instruction=get_vision_analyzer_instructions(),
        input_schema=VisionAnalysisRequest,
        output_schema=VisionAnalysisResponse,
        output_key="vision_analysis",
        after_agent_callback=log_agent_execution,
        # No tools needed - the model has built-in vision capabilities
        # The model can directly process images when they are provided in the conversation
    )
