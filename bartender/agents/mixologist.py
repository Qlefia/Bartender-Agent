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

"""Mixologist Agent for creating unique cocktail recipes with RAG search capabilities."""

import os
from google.adk.agents import Agent
from google.adk.tools.retrieval.vertex_ai_rag_retrieval import VertexAiRagRetrieval
from vertexai.preview import rag
from ..prompts import get_mixologist_instructions
from ..callbacks import (
    validate_orchestrator_params,
    log_agent_execution,
    log_tool_execution,
)
from ..schemas import CocktailRequest, CocktailResponse


def create_mixologist_agent() -> Agent:
    """Create the Mixologist agent.

    This agent creates unique cocktail recipes and can search for existing recipes
    and techniques using RAG retrieval. It combines traditional techniques with creative flair.

    Returns:
        Agent: Configured Mixologist agent with RAG search capabilities, schemas, and callbacks
    """
    # Create RAG retrieval tool for cocktail knowledge
    cocktail_rag_retrieval = VertexAiRagRetrieval(
        name="search_cocktail_recipes",
        description=(
            "Use this tool to search for existing cocktail recipes, techniques, and information "
            "from the cocktail knowledge base. Search for recipes, ingredients, "
            "preparation methods, glassware, and historical context to inspire new creations."
        ),
        rag_resources=[
            rag.RagResource(
                # Use the existing RAG corpus from environment
                rag_corpus=os.environ.get("RAG_CORPUS")
            )
        ],
        similarity_top_k=10,
        vector_distance_threshold=0.6,
    )

    return Agent(
        name="mixologist_agent",
        model=os.environ.get("MIXOLOGIST_MODEL", "gemini-2.5-flash"),
        description="Creates unique cocktail recipes and searches existing recipes for inspiration",
        instruction=get_mixologist_instructions(),
        tools=[cocktail_rag_retrieval],
        input_schema=CocktailRequest,
        output_schema=CocktailResponse,
        output_key="cocktail_recipe",
        before_tool_callback=validate_orchestrator_params,
        after_agent_callback=log_agent_execution,
        after_tool_callback=log_tool_execution,
    )
