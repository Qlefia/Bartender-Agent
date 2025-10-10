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
from ..callbacks import (
    validate_orchestrator_params,
    log_agent_execution,
    log_tool_execution,
)
from ..schemas import CalculationRequest, CalculationResponse


def scale_recipe(
    original_servings: int, target_servings: int, ingredients: str
) -> dict:
    """Scale a cocktail recipe to a different number of servings.

    Args:
        original_servings: Original number of servings
        target_servings: Target number of servings
        ingredients: String containing ingredient measurements

    Returns:
        dict: Structured response with scaling results
    """
    if original_servings <= 0 or target_servings <= 0:
        return {
            "status": "error",
            "error_message": "Number of servings must be positive",
        }

    scale_factor = target_servings / original_servings

    return {
        "status": "success",
        "operation": "scale_recipe",
        "scale_factor": scale_factor,
        "original_servings": original_servings,
        "target_servings": target_servings,
        "scaled_ingredients": f"Recipe scaled by factor {scale_factor:.2f} for {target_servings} servings",
        "formula": f"scale_factor = target_servings / original_servings = {target_servings} / {original_servings} = {scale_factor:.2f}",
    }


def convert_measurements(amount: float, from_unit: str, to_unit: str) -> dict:
    """Convert measurements between different units.

    Args:
        amount: Amount to convert
        from_unit: Source unit (oz, ml, tsp, etc.)
        to_unit: Target unit (oz, ml, tsp, etc.)

    Returns:
        dict: Structured response with conversion results
    """
    # Basic conversion logic - in real implementation would have full conversion table
    conversions = {
        ("oz", "ml"): 29.5735,
        ("ml", "oz"): 0.033814,
        ("tsp", "ml"): 4.92892,
        ("ml", "tsp"): 0.202884,
    }

    conversion_factor = conversions.get((from_unit.lower(), to_unit.lower()))

    if conversion_factor is None:
        return {
            "status": "error",
            "error_message": f"Conversion from {from_unit} to {to_unit} is not supported",
            "supported_conversions": list(conversions.keys()),
        }

    converted_amount = amount * conversion_factor

    return {
        "status": "success",
        "operation": "convert_measurements",
        "original_amount": amount,
        "original_unit": from_unit,
        "converted_amount": round(converted_amount, 2),
        "converted_unit": to_unit,
        "conversion_factor": conversion_factor,
        "formula": f"{amount} {from_unit} × {conversion_factor} = {converted_amount:.2f} {to_unit}",
    }


def calculate_alcohol_content(volume_ml: float, abv_percent: float) -> dict:
    """Calculate alcohol content in a drink.

    Args:
        volume_ml: Volume of the drink in milliliters
        abv_percent: Alcohol by volume percentage

    Returns:
        dict: Structured response with alcohol content calculation
    """
    if volume_ml <= 0:
        return {"status": "error", "error_message": "Volume must be positive"}

    if abv_percent < 0 or abv_percent > 100:
        return {
            "status": "error",
            "error_message": "ABV percentage must be between 0 and 100",
        }

    alcohol_ml = volume_ml * (abv_percent / 100)
    alcohol_oz = alcohol_ml * 0.033814

    return {
        "status": "success",
        "operation": "calculate_alcohol_content",
        "total_volume_ml": volume_ml,
        "abv_percent": abv_percent,
        "alcohol_volume_ml": round(alcohol_ml, 1),
        "alcohol_volume_oz": round(alcohol_oz, 2),
        "formula": f"alcohol_ml = volume_ml × (abv_percent / 100) = {volume_ml} × ({abv_percent} / 100) = {alcohol_ml:.1f}ml",
        "summary": f"Alcohol content: {alcohol_ml:.1f}ml ({alcohol_oz:.2f}oz) at {abv_percent}% ABV",
    }


def create_calculator_agent() -> Agent:
    """Create the Calculator agent.

    This agent handles mathematical operations for cocktail recipes including
    scaling, unit conversions, and alcohol content calculations.

    Returns:
        Agent: Configured Calculator agent with input/output schemas and callbacks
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
        input_schema=CalculationRequest,
        output_schema=CalculationResponse,
        output_key="calculation_result",
        before_tool_callback=validate_orchestrator_params,
        after_agent_callback=log_agent_execution,
        after_tool_callback=log_tool_execution,
    )
