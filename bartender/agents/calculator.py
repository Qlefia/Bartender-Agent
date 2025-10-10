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

"""Calculator Agent for cocktail recipe mathematics and scaling."""

import os
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from ..prompts import get_calculator_instructions


def scale_recipe(original_servings: int, target_servings: int, ingredients: str) -> str:
    """Scale a cocktail recipe to a different number of servings.

    Args:
        original_servings: Original number of servings
        target_servings: Target number of servings
        ingredients: String containing ingredient measurements

    Returns:
        str: Scaled recipe with new measurements
    """
    if original_servings <= 0 or target_servings <= 0:
        return "Error: Number of servings must be positive"
    
    scale_factor = target_servings / original_servings
    return f"Recipe scaled by factor {scale_factor:.2f} for {target_servings} servings"


def convert_measurements(amount: float, from_unit: str, to_unit: str) -> str:
    """Convert measurements between different units.

    Args:
        amount: Amount to convert
        from_unit: Source unit (oz, ml, tsp, etc.)
        to_unit: Target unit (oz, ml, tsp, etc.)

    Returns:
        str: Converted measurement
    """
    # Basic conversion logic - in real implementation would have full conversion table
    conversions = {
        ("oz", "ml"): 29.5735,
        ("ml", "oz"): 0.033814,
        ("tsp", "ml"): 4.92892,
        ("ml", "tsp"): 0.202884,
    }

    conversion_factor = conversions.get((from_unit, to_unit), 1.0)
    converted_amount = amount * conversion_factor

    return f"{amount} {from_unit} = {converted_amount:.2f} {to_unit}"


def calculate_alcohol_content(volume_ml: float, abv_percent: float) -> str:
    """Calculate alcohol content in a drink.

    Args:
        volume_ml: Volume of the drink in milliliters
        abv_percent: Alcohol by volume percentage

    Returns:
        str: Alcohol content calculation
    """
    alcohol_ml = volume_ml * (abv_percent / 100)
    alcohol_oz = alcohol_ml * 0.033814

    return f"Alcohol content: {alcohol_ml:.1f}ml ({alcohol_oz:.2f}oz) at {abv_percent}% ABV"


def create_calculator_agent() -> Agent:
    """Create the Calculator agent.

    This agent handles mathematical operations for cocktail recipes including
    scaling, unit conversions, and alcohol content calculations.

    Returns:
        Agent: Configured Calculator agent
    """
    # Create function tools for mathematical operations
    scale_tool = FunctionTool(func=scale_recipe)
    convert_tool = FunctionTool(func=convert_measurements)
    alcohol_tool = FunctionTool(func=calculate_alcohol_content)

    return Agent(
        name="calculator_agent",
        model=os.environ.get("CALCULATOR_MODEL", "gemini-2.5-flash"),
        description="Handles cocktail recipe mathematics, scaling, and calculations",
        instruction=get_calculator_instructions(),
        tools=[scale_tool, convert_tool, alcohol_tool],
    )
