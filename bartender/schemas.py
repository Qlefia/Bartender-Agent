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

"""Pydantic schemas for bartender agents according to ADK standards."""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum


class InspirationType(str, Enum):
    """Enum for inspiration types to ensure consistent values."""

    IMAGE = "image"
    CHARACTER = "character"
    RECIPE = "recipe"
    VISION_ANALYSIS = "vision_analysis"
    ANALYSIS_AND_CHARACTER = "analysis_and_character"
    CHARACTER_AND_ART = "character_and_art"
    CHARACTER_AND_IMAGE = "character_and_image"


class CocktailRequest(BaseModel):
    """Input schema for cocktail creation requests."""

    inspiration_type: str = Field(
        description="Type of inspiration: image, character, or recipe"
    )
    user_input: str = Field(description="User's specific request or description")


class CocktailResponse(BaseModel):
    """Output schema for cocktail creation responses."""

    cocktail_name: str = Field(description="Name of the created cocktail")
    concept: str = Field(description="Concept or theme behind the cocktail")
    ingredients: List[str] = Field(
        description="List of ingredients with precise measurements"
    )
    instructions: str = Field(description="Step-by-step preparation instructions")
    glassware: str = Field(description="Recommended glassware for serving")
    garnish: str = Field(description="Recommended garnish for the cocktail")
    flavor_profile: str = Field(
        description="Description of the cocktail's flavor profile"
    )
    difficulty: str = Field(
        description="Difficulty level of preparation (e.g., Easy, Medium, Hard)"
    )
    prep_time: str = Field(description="Estimated preparation time")
    notes: Optional[str] = Field(
        default=None, description="Special notes or connection to the inspiration"
    )
    references: Optional[List[str]] = Field(
        default=None,
        description="References to any existing recipes that inspired the creation",
    )


class VisionAnalysisRequest(BaseModel):
    """Input schema for vision analysis requests."""

    image_description: str = Field(
        description="Description of the image provided for analysis"
    )


class VisionAnalysisResponse(BaseModel):
    """Output schema for vision analysis responses."""

    primary_color_scheme: str = Field(
        description="Dominant color palette observed in the image"
    )
    mood_atmosphere: str = Field(
        description="Inferred mood and atmosphere from the visual elements"
    )
    key_visual_elements: List[str] = Field(
        description="Key visual elements that could inspire cocktail design"
    )
    suggested_flavor_profiles: List[str] = Field(
        description="Suggested flavor profiles based on colors and mood"
    )
    recommended_glassware_style: str = Field(
        description="Recommended glassware style based on the aesthetic"
    )
    presentation_suggestions: str = Field(
        description="Presentation and serving suggestions based on visual style"
    )


class InspirationSearchRequest(BaseModel):
    """Input schema for inspiration search requests."""

    query: str = Field(
        description="Search query for cultural references, character styles, or trends"
    )


class InspirationSearchResponse(BaseModel):
    """Output schema for inspiration search responses."""

    character_theme_analysis: str = Field(
        description="Analysis of the character or theme"
    )
    associated_colors_aesthetics: List[str] = Field(
        description="Associated colors and aesthetics"
    )
    flavor_profile_suggestions: List[str] = Field(
        description="Flavor profile suggestions"
    )
    cultural_historical_context: Optional[str] = Field(
        default=None, description="Cultural or historical context found"
    )
    modern_interpretations: Optional[str] = Field(
        default=None, description="Modern interpretations or twists"
    )
    presentation_styling_ideas: str = Field(
        description="Presentation and styling ideas"
    )
    search_results_summary: Optional[str] = Field(
        default=None, description="Summary of search results"
    )


class CalculationRequest(BaseModel):
    """Input schema for calculation requests."""

    operation: str = Field(
        description="Type of calculation: scale_recipe, convert_measurements, calculate_alcohol_content"
    )
    params: Dict[str, Any] = Field(
        description="Parameters for the specific calculation operation"
    )


class CalculationResponse(BaseModel):
    """Output schema for calculation responses."""

    status: str = Field(description="Status of the calculation: success or error")
    operation: str = Field(description="The performed operation")
    result: Dict[str, Any] = Field(description="Detailed results of the calculation")
    error_message: Optional[str] = Field(
        default=None, description="Error message if the calculation failed"
    )
