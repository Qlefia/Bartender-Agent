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

"""DateTime tool for ADK agents to get current date and time for recipe context."""

import datetime
from zoneinfo import ZoneInfo
from typing import Dict, Any


def get_current_time(timezone: str = "UTC") -> Dict[str, Any]:
    """Get current date and time for recipe and trend context.

    This tool provides current date/time information to help the LLM understand:
    - What year it is for seasonal recipes and trends
    - Current time for appropriate drink suggestions
    - Day of week for context (weekend vs weekday drinks)

    Args:
        timezone: Timezone identifier (e.g., 'UTC', 'America/New_York', 'Europe/London')

    Returns:
        Dict with current date and time information for recipe context
    """
    try:
        tz = ZoneInfo(timezone)
        now = datetime.datetime.now(tz)

        # Determine season based on month
        month = now.month
        if month in [12, 1, 2]:
            season = "winter"
        elif month in [3, 4, 5]:
            season = "spring"
        elif month in [6, 7, 8]:
            season = "summer"
        else:
            season = "autumn"

        # Determine time of day context
        hour = now.hour
        if 6 <= hour < 12:
            time_context = "morning"
        elif 12 <= hour < 17:
            time_context = "afternoon"
        elif 17 <= hour < 22:
            time_context = "evening"
        else:
            time_context = "night"

        # Determine if weekend
        is_weekend = now.weekday() >= 5  # Saturday = 5, Sunday = 6

        return {
            "status": "success",
            "current_year": now.year,
            "current_date": now.strftime("%Y-%m-%d"),
            "current_time": now.strftime("%H:%M:%S"),
            "timezone": timezone,
            "day_of_week": now.strftime("%A"),
            "month": now.strftime("%B"),
            "season": season,
            "time_context": time_context,
            "is_weekend": is_weekend,
            "context_summary": f"It's {now.strftime('%A, %B %d, %Y')} at {now.strftime('%H:%M')} {timezone} - {season} {time_context}",
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Invalid timezone '{timezone}': {str(e)}",
        }
