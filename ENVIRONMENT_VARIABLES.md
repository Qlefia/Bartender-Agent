# Environment Variables Configuration

This document describes all environment variables used by the Professional Bartender Agent System.

## Required Variables

### Cloud Configuration

```bash
# Your cloud project ID
GOOGLE_CLOUD_PROJECT=your-project-id

# Your cloud location (e.g., us-central1, us-east1)
GOOGLE_CLOUD_LOCATION=us-central1

# Your RAG corpus ID for cocktail knowledge
RAG_CORPUS=projects/123/locations/us-central1/ragCorpora/456
```

## Optional Model Configuration

You can customize which AI models each agent uses by setting these environment variables. If not set, the system will use the default models.

### Agent-Specific Models

```bash
# Master Bartender Orchestrator - Main coordinator agent
# Recommended: gemini-2.5-flash, gemini-2.5-pro
ORCHESTRATOR_MODEL=gemini-2.5-flash

# Vision Analyzer - Analyzes images for cocktail inspiration
# MUST have vision capabilities: gemini-2.0-flash-exp (recommended), gemini-2.5-flash, gemini-2.5-pro
VISION_ANALYZER_MODEL=gemini-2.0-flash-exp

# Inspiration Search - Finds cultural references and trends
# Recommended: gemini-2.5-flash, gemini-2.5-pro
INSPIRATION_SEARCH_MODEL=gemini-2.5-flash

# Mixologist - Creates unique cocktail recipes and searches existing recipes for inspiration
# Recommended: gemini-2.5-flash, gemini-2.5-pro (for creativity and search)
MIXOLOGIST_MODEL=gemini-2.5-flash

# Calculator Agent - Handles recipe mathematics and scaling
# Recommended: gemini-2.5-flash (sufficient for calculations)
CALCULATOR_MODEL=gemini-2.5-flash
```

## Model Recommendations

### For Production Use

```bash
# Use more powerful models for better quality
ORCHESTRATOR_MODEL=gemini-2.5-pro
VISION_ANALYZER_MODEL=gemini-2.0-flash-exp  # Best vision model
INSPIRATION_SEARCH_MODEL=gemini-2.5-pro
MIXOLOGIST_MODEL=gemini-2.5-pro  # Better creativity and search
CALCULATOR_MODEL=gemini-2.5-flash
```

### For Development/Testing (Cost-Effective)

```bash
# Use faster, cheaper models for development
ORCHESTRATOR_MODEL=gemini-2.5-flash
VISION_ANALYZER_MODEL=gemini-2.0-flash-exp  # Best vision model
INSPIRATION_SEARCH_MODEL=gemini-2.5-flash
MIXOLOGIST_MODEL=gemini-2.5-flash
CALCULATOR_MODEL=gemini-2.5-flash
```

### For Maximum Quality

```bash
# Use the most powerful models available
ORCHESTRATOR_MODEL=gemini-2.5-pro
VISION_ANALYZER_MODEL=gemini-2.0-flash-exp  # Best vision model
INSPIRATION_SEARCH_MODEL=gemini-2.5-pro
MIXOLOGIST_MODEL=gemini-2.5-pro
CALCULATOR_MODEL=gemini-2.5-pro
```

## Model Capabilities

### Gemini 2.5 Flash

- **Best for**: Fast responses, vision analysis, general tasks
- **Strengths**: Speed, cost-effectiveness, vision capabilities, improved reasoning
- **Use cases**: Vision Analyzer, Calculator Agent, general coordination

### Gemini 2.5 Pro

- **Best for**: Complex reasoning, creativity, detailed analysis
- **Strengths**: High quality responses, better reasoning, advanced capabilities
- **Use cases**: Mixologist, Inspiration Search

### Gemini 2.5 Flash

- **Best for**: Balanced performance and cost
- **Strengths**: Good quality with reasonable speed, vision capabilities
- **Use cases**: General purpose, development, testing, vision tasks

## Setup Instructions

1. **Copy the example file:**

   ```bash
   cp .env.example .env
   ```

2. **Edit your .env file with your configuration:**

   ```bash
   # Required
   GOOGLE_CLOUD_PROJECT=your-project-id
   GOOGLE_CLOUD_LOCATION=us-central1
   RAG_CORPUS=projects/123/locations/us-central1/ragCorpora/456

   # Optional - customize models as needed
   ORCHESTRATOR_MODEL=gemini-2.5-flash
   VISION_ANALYZER_MODEL=gemini-2.5-flash
   INSPIRATION_SEARCH_MODEL=gemini-2.5-flash
   MIXOLOGIST_MODEL=gemini-2.5-flash
   CALCULATOR_MODEL=gemini-2.5-flash
   ```

3. **Verify your configuration:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Models configured:', {k: v for k, v in os.environ.items() if k.endswith('_MODEL')})"
   ```

## Notes

- **Vision Analyzer**: Must use a model with vision capabilities (gemini-2.0-flash recommended)
- **Default Models**: If no model is specified, the system defaults to gemini-2.0-flash
- **Model Availability**: Ensure the models you specify are available in your region
- **Cost Considerations**: More powerful models (gemini-1.5-pro) cost more per request
- **Performance**: Balance between response quality and speed based on your needs
