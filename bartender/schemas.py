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


class CocktailRequest(BaseModel):
    """Input schema for cocktail creation requests."""

    inspiration_type: str = Field(
        description="Type of inspiration: image, character, recipe, vision_analysis, analysis_and_character, or character_and_art"
    )
    user_input: str = Field(
        description="User's specific request or description (can be JSON string with detailed cocktail parameters)"
    )


class CocktailResponse(BaseModel):
    """Output schema for cocktail creation responses."""

    cocktail_name: str = Field(description="Evocative name that reflects the concept")
    concept: str = Field(
        description="Brief 1-2 sentence narrative explaining the drink's story and connection to inspiration"
    )
    ingredients: List[str] = Field(
        description="Precise list of ingredients with measurements in ml, specifying brands and house-made components"
    )
    preparation_instructions: str = Field(
        description="Clear, step-by-step preparation instructions with specific techniques"
    )
    glassware: str = Field(
        description="Specific glassware type (e.g., 'Chilled Rocks glass or any short tumbler you have')"
    )
    garnish: str = Field(
        description="Garnish description and its purpose (functional, aromatic, edible)"
    )
    flavor_profile: str = Field(
        description="Short, evocative description of the taste and texture journey"
    )
    home_friendly_adaptation: Optional[str] = Field(
        default=None,
        description="Home-friendly adaptations including ingredient swaps and technique simplifications (if applicable)",
    )
    connection_to_inspiration: Optional[str] = Field(
        default=None,
        description="Final note explicitly linking 2-3 key choices back to the original analysis",
    )


class VisionAnalysisRequest(BaseModel):
    """Input schema for vision analysis requests."""

    image_description: str = Field(
        description="Description of the image provided for analysis"
    )


class ObjectiveVisualDecomposition(BaseModel):
    """Part 1: Objective visual analysis without interpretation."""

    color_palette: str = Field(
        description="Dominant colors with descriptive names (e.g., 'Deep Indigo,' 'Burnt Orange')"
    )
    composition_subject: str = Field(
        description="Main focus, background, and arrangement of elements (symmetrical, chaotic, minimalist)"
    )
    lighting_atmosphere: str = Field(
        description="Light source, quality, and resulting atmosphere (Mysterious, Energetic, Serene, etc.)"
    )
    key_textures_patterns: str = Field(
        description="Visible textures and patterns (e.g., 'Rough-hewn wood,' 'glossy silk')"
    )
    character_indicator: str = Field(
        description="CHARACTER DETECTED: [description] or NO CHARACTER DETECTED"
    )


class ConceptualTranslationForMixology(BaseModel):
    """Part 2: Creative translation of visual elements into cocktail concepts."""

    core_concept_narrative: str = Field(
        description="Single powerful concept for the drink with 'Because...' justification"
    )
    flavor_aroma_profile: str = Field(
        description="Flavor profiles with justification linking back to specific visual observations"
    )
    texture_mouthfeel: str = Field(
        description="Proposed texture with justification and suggested techniques"
    )
    glassware_presentation_style: str = Field(
        description="Recommended glassware and garnish with justification"
    )


class VisionAnalysisResponse(BaseModel):
    """Output schema for vision analysis responses with two-stage structure."""

    objective_visual_decomposition: ObjectiveVisualDecomposition = Field(
        description="Part 1: Objective description of what is visually present"
    )
    conceptual_translation_for_mixology: ConceptualTranslationForMixology = Field(
        description="Part 2: Creative translation into actionable cocktail concepts"
    )


class InspirationSearchRequest(BaseModel):
    """Input schema for inspiration search requests."""

    query: str = Field(
        description="Search query for cultural references, character styles, or trends"
    )


class InDepthNarrativeCulturalDeconstruction(BaseModel):
    """Part 1: In-depth narrative and cultural deconstruction."""

    core_essence_identity: str = Field(
        description="Fundamental truth of the character or concept in one sentence."
    )
    defining_traits_duality: str = Field(
        description="Key personality traits, core conflicts, or dualities."
    )
    symbolism_key_motifs: str = Field(
        description="Recurring symbols, objects, colors, or themes."
    )
    sensory_world: str = Field(
        description="Sounds, smells, textures, and tastes associated with the inspiration."
    )
    cultural_context: str = Field(
        description="Origin, genre, or artistic movement of the inspiration."
    )


class CreativeSynthesisForMixology(BaseModel):
    """Part 2: Creative synthesis of narrative elements into cocktail concepts."""

    liquid_metaphor_core_concept: str = Field(
        description="Central narrative for the cocktail with 'Because...' justification."
    )
    flavor_profile_character_arc: str = Field(
        description="Flavor profile with justification linking to character arc or narrative."
    )
    ingredients_as_symbols: str = Field(
        description="Recommended ingredients as symbols with 'Because...' justification."
    )
    technique_as_narrative_element: str = Field(
        description="Suggested techniques as narrative elements with 'Because...' justification."
    )
    presentation_as_embodiment: str = Field(
        description="Presentation ideas with 'Because...' justification."
    )


class InspirationSearchResponse(BaseModel):
    """Output schema for inspiration search responses with two-stage structure."""

    in_depth_narrative_cultural_deconstruction: (
        InDepthNarrativeCulturalDeconstruction
    ) = Field(description="Part 1: Objective deconstruction of the inspiration.")
    creative_synthesis_for_mixology: CreativeSynthesisForMixology = Field(
        description="Part 2: Creative translation into actionable cocktail concepts."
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
