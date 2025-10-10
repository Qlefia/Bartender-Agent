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

"""Callback functions for bartender agents according to ADK standards."""

from typing import Optional, Dict, Any
from google.adk.tools.base_tool import BaseTool
from google.adk.tools.tool_context import ToolContext
from google.adk.agents.callback_context import CallbackContext
from google.genai import types
from bartender.schemas import InspirationType

# Removed ErrorResponse import as it's not needed for callbacks


# URL validation functions removed - vision_analyzer now works with text descriptions only


def validate_orchestrator_params(
    tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext
) -> Optional[Dict]:
    """Validates parameters for orchestrator agent tools."""
    tool_name = tool.name
    agent_name = tool_context.agent_name

    print(
        f"[Callback] Validating orchestrator tool '{tool_name}' in agent '{agent_name}' with args: {args}"
    )

    # Get validation rules from session state or use defaults
    validation_rules = tool_context.state.get(
        "validation_rules", _get_default_validation_rules()
    )

    # Apply validation rules for this tool
    validation_result = _apply_validation_rules(tool_name, args, validation_rules)

    if validation_result:
        return validation_result

    print("[Callback] Orchestrator validation passed - allowing tool execution")
    return None


def _get_default_validation_rules() -> Dict[str, Dict[str, Any]]:
    """Get default validation rules for different tools."""
    return {
        "vision_analyzer": {
            "image_description": {
                "type": "string",
                "required": True,
                "min_length": 1,
                "error_message": "image_description must be a non-empty string",
            }
        },
        "inspiration_search_agent": {
            "query": {
                "type": "string",
                "required": True,
                "min_length": 1,
                "error_message": "Search query cannot be empty",
            }
        },
        "mixologist_agent": {
            "inspiration_type": {
                "type": "string",
                "required": True,
                "allowed_values": [e.value for e in InspirationType],
                "error_message": f"inspiration_type must be one of: {', '.join([e.value for e in InspirationType])}",
            },
            "user_input": {
                "type": "string",
                "required": True,
                "min_length": 1,
                "error_message": "user_input must be a non-empty string",
            },
        },
        "calculator_agent": {
            "operation": {
                "type": "string",
                "required": True,
                "allowed_values": [
                    "scale_recipe",
                    "convert_measurements",
                    "calculate_alcohol_content",
                ],
                "error_message": "operation must be one of: scale_recipe, convert_measurements, calculate_alcohol_content",
            },
            "params": {
                "type": "dict",
                "required": True,
                "error_message": "params must be a dictionary",
            },
        },
        # FunctionTool validation rules
        "scale_recipe": {
            "original_servings": {
                "type": "integer",
                "required": True,
                "min_value": 1,
                "error_message": "original_servings must be a positive integer",
            },
            "target_servings": {
                "type": "integer",
                "required": True,
                "min_value": 1,
                "error_message": "target_servings must be a positive integer",
            },
            "ingredients": {
                "type": "string",
                "required": True,
                "min_length": 1,
                "error_message": "ingredients must be a non-empty string",
            },
        },
        "convert_measurements": {
            "amount": {
                "type": "number",
                "required": True,
                "min_value": 0.01,
                "error_message": "amount must be a positive number",
            },
            "from_unit": {
                "type": "string",
                "required": True,
                "min_length": 1,
                "error_message": "from_unit must be a non-empty string",
            },
            "to_unit": {
                "type": "string",
                "required": True,
                "min_length": 1,
                "error_message": "to_unit must be a non-empty string",
            },
        },
        "calculate_alcohol_content": {
            "volume_ml": {
                "type": "number",
                "required": True,
                "min_value": 0.01,
                "error_message": "volume_ml must be a positive number",
            },
            "abv_percent": {
                "type": "number",
                "required": True,
                "min_value": 0,
                "max_value": 100,
                "error_message": "abv_percent must be between 0 and 100",
            },
        },
        "search_cocktail_recipes": {
            "query": {
                "type": "string",
                "required": True,
                "min_length": 3,
                "error_message": "Search query must be at least 3 characters long",
            }
        },
        "google_search": {
            "query": {
                "type": "string",
                "required": True,
                "min_length": 3,
                "error_message": "Search query must be at least 3 characters long",
            }
        },
        "get_current_time": {
            "timezone": {
                "type": "string",
                "required": False,
                "min_length": 1,
                "error_message": "Timezone must be a valid timezone identifier",
            }
        },
    }


def _apply_validation_rules(
    tool_name: str, args: Dict[str, Any], rules: Dict[str, Dict[str, Any]]
) -> Optional[Dict]:
    """Apply validation rules to tool arguments."""
    if tool_name not in rules:
        return None

    tool_rules = rules[tool_name]

    for param_name, rule in tool_rules.items():
        value = args.get(param_name)

        # Check required parameters
        if rule.get("required", False) and (value is None or value == ""):
            return {
                "status": "error",
                "error_message": rule.get(
                    "error_message", f"Parameter '{param_name}' is required"
                ),
            }

        # Skip validation if parameter is not provided and not required
        if value is None:
            continue

        # Type validation
        if rule.get("type") == "string":
            if not isinstance(value, str):
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message", f"Parameter '{param_name}' must be a string"
                    ),
                }

            # String length validation
            min_length = rule.get("min_length", 0)
            if len(value.strip()) < min_length:
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message",
                        f"Parameter '{param_name}' must be at least {min_length} characters long",
                    ),
                }

        # URL validation removed - not needed for vision_analyzer

        elif rule.get("type") == "dict":
            if not isinstance(value, dict):
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message",
                        f"Parameter '{param_name}' must be a dictionary",
                    ),
                }

        elif rule.get("type") == "integer":
            if not isinstance(value, int):
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message", f"Parameter '{param_name}' must be an integer"
                    ),
                }

            # Integer range validation
            min_value = rule.get("min_value")
            max_value = rule.get("max_value")
            if min_value is not None and value < min_value:
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message",
                        f"Parameter '{param_name}' must be at least {min_value}",
                    ),
                }
            if max_value is not None and value > max_value:
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message",
                        f"Parameter '{param_name}' must be at most {max_value}",
                    ),
                }

        elif rule.get("type") == "number":
            if not isinstance(value, (int, float)):
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message", f"Parameter '{param_name}' must be a number"
                    ),
                }

            # Number range validation
            min_value = rule.get("min_value")
            max_value = rule.get("max_value")
            if min_value is not None and value < min_value:
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message",
                        f"Parameter '{param_name}' must be at least {min_value}",
                    ),
                }
            if max_value is not None and value > max_value:
                return {
                    "status": "error",
                    "error_message": rule.get(
                        "error_message",
                        f"Parameter '{param_name}' must be at most {max_value}",
                    ),
                }

        # Allowed values validation
        allowed_values = rule.get("allowed_values")
        if allowed_values and value not in allowed_values:
            return {
                "status": "error",
                "error_message": rule.get(
                    "error_message",
                    f"Parameter '{param_name}' must be one of: {', '.join(allowed_values)}",
                ),
            }

    return None


def update_validation_rules(
    tool_context: ToolContext, new_rules: Dict[str, Dict[str, Any]]
) -> None:
    """Update validation rules in session state."""
    current_rules = tool_context.state.get(
        "validation_rules", _get_default_validation_rules()
    )
    current_rules.update(new_rules)
    tool_context.state["validation_rules"] = current_rules
    print(f"[Callback] Updated validation rules: {list(new_rules.keys())}")


def add_tool_validation_rule(
    tool_context: ToolContext, tool_name: str, param_name: str, rule: Dict[str, Any]
) -> None:
    """Add a single validation rule for a specific tool parameter."""
    current_rules = tool_context.state.get(
        "validation_rules", _get_default_validation_rules()
    )

    if tool_name not in current_rules:
        current_rules[tool_name] = {}

    current_rules[tool_name][param_name] = rule
    tool_context.state["validation_rules"] = current_rules
    print(f"[Callback] Added validation rule for {tool_name}.{param_name}")


# Legacy validation functions removed - now using universal configurable validation system


def log_agent_execution(callback_context: CallbackContext) -> Optional[types.Content]:
    """
    Logs agent execution for monitoring and debugging.

    According to ADK documentation, after_agent_callback should:
    - Return None to use agent's original output
    - Return Content to replace agent's output
    """
    agent_name = callback_context.agent_name
    invocation_id = callback_context.invocation_id
    current_state = callback_context.state.to_dict()

    print(f"[Callback] Agent '{agent_name}' completed execution (Inv: {invocation_id})")
    print(f"[Callback] Current state keys: {list(current_state.keys())}")

    # Update execution count in state
    execution_count = current_state.get("execution_count", 0)
    callback_context.state["execution_count"] = execution_count + 1
    callback_context.state["last_agent"] = agent_name

    # Return None to use agent's original output
    return None


def log_tool_execution(
    tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext, tool_response: Dict
) -> Optional[Dict]:
    """
    Logs tool execution for monitoring and debugging.

    According to ADK documentation, after_tool_callback should:
    - Return None to use original tool response
    - Return Dict to modify tool response
    """
    tool_name = tool.name
    agent_name = tool_context.agent_name

    print(f"[Callback] Tool '{tool_name}' completed in agent '{agent_name}'")
    print(f"[Callback] Args used: {args}")
    print(f"[Callback] Response: {tool_response}")

    # Update tool usage count in state
    tool_usage_key = f"{tool_name}_usage_count"
    current_count = tool_context.state.get(tool_usage_key, 0)
    tool_context.state[tool_usage_key] = current_count + 1

    # Return None to use original tool response
    return None
