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

"""Example usage of the Professional Bartender Agent System."""

import asyncio
from google.adk.runners import InMemoryRunner
from google.genai import types
from .agent import root_agent


async def example_character_style_cocktail():
    """Example: Create a cocktail in the style of a character."""
    print("=== Character Style Cocktail Example ===")

    runner = InMemoryRunner(agent=root_agent)
    session = runner.session_service.create_session(
        app_name="bartender_app", user_id="user123"
    )

    query = "Create a cocktail in the style of Tony Stark (Iron Man) - technological, sophisticated, and innovative"
    content = types.Content(role="user", parts=[types.Part(text=query)])

    print(f"User Query: {query}")
    print("\nAgent Response:")

    async for event in runner.run_async(
        user_id=session.user_id, session_id=session.id, new_message=content
    ):
        if event.is_final_response():
            print(event.content.parts[0].text.strip())
            break


async def example_image_based_cocktail():
    """Example: Create a cocktail based on an image."""
    print("\n=== Image-Based Cocktail Example ===")

    runner = InMemoryRunner(agent=root_agent)
    session = runner.session_service.create_session(
        app_name="bartender_app", user_id="user123"
    )

    # Note: In a real implementation, you would provide an actual image
    query = "I have an image of a sunset over the ocean with warm orange and pink colors. Create a cocktail that captures this mood and atmosphere."
    content = types.Content(role="user", parts=[types.Part(text=query)])

    print(f"User Query: {query}")
    print("\nAgent Response:")

    async for event in runner.run_async(
        user_id=session.user_id, session_id=session.id, new_message=content
    ):
        if event.is_final_response():
            print(event.content.parts[0].text.strip())
            break


async def example_recipe_scaling():
    """Example: Scale a cocktail recipe."""
    print("\n=== Recipe Scaling Example ===")

    runner = InMemoryRunner(agent=root_agent)
    session = runner.session_service.create_session(
        app_name="bartender_app", user_id="user123"
    )

    query = "I have a recipe for a Margarita that serves 1 person. Scale it to serve 15 people for a party."
    content = types.Content(role="user", parts=[types.Part(text=query)])

    print(f"User Query: {query}")
    print("\nAgent Response:")

    async for event in runner.run_async(
        user_id=session.user_id, session_id=session.id, new_message=content
    ):
        if event.is_final_response():
            print(event.content.parts[0].text.strip())
            break


async def example_classic_modification():
    """Example: Modify a classic cocktail."""
    print("\n=== Classic Cocktail Modification Example ===")

    runner = InMemoryRunner(agent=root_agent)
    session = runner.session_service.create_session(
        app_name="bartender_app", user_id="user123"
    )

    query = "Create a variation of the classic Old Fashioned but with a modern twist - maybe using different spirits or unique ingredients."
    content = types.Content(role="user", parts=[types.Part(text=query)])

    print(f"User Query: {query}")
    print("\nAgent Response:")

    async for event in runner.run_async(
        user_id=session.user_id, session_id=session.id, new_message=content
    ):
        if event.is_final_response():
            print(event.content.parts[0].text.strip())
            break


async def run_all_examples():
    """Run all example scenarios."""
    try:
        await example_character_style_cocktail()
        await example_image_based_cocktail()
        await example_recipe_scaling()
        await example_classic_modification()
    except Exception as e:
        print(f"Error running examples: {e}")
        print("Make sure your environment variables are properly configured.")


if __name__ == "__main__":
    # Run examples
    asyncio.run(run_all_examples())
