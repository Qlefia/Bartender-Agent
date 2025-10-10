# Professional Bartender Agent System

[![ADK](https://img.shields.io/badge/ADK-Google%20Agent%20Development%20Kit-blue)](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-builder/overview)
[![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![Vertex AI](https://img.shields.io/badge/Vertex%20AI-Google%20Cloud-orange)](https://cloud.google.com/vertex-ai)

## Overview

This is a sophisticated multi-agent system for professional cocktail creation and mixology assistance. The system consists of a Master Bartender Orchestrator that coordinates specialized agents to create perfect cocktails based on user requests, images, character styles, and cultural references.

This system provides professional cocktail recommendations through coordinated specialized agents. User queries are processed by the Master Bartender Orchestrator, which determines the appropriate workflow and coordinates between specialized agents including Vision Analyzer, Inspiration Search, Mixologist, and Calculator agents.

## Agent Details

| Attribute            | Details                                                                        |
| :------------------- | :----------------------------------------------------------------------------- |
| **Interaction Type** | Conversational                                                                 |
| **Complexity**       | Advanced                                                                       |
| **Agent Type**       | Multi-Agent System                                                             |
| **Components**       | Orchestrator, Specialized Agents, Tools, RAG, Vision Analysis, Internet Search |
| **Vertical**         | Food & Beverage                                                                |

### Agent Architecture

The system features a Master Bartender Orchestrator that coordinates four specialized agents:

1. **Vision Analyzer Agent** - Analyzes images for cocktail inspiration
2. **Inspiration Search Agent** - Finds cultural references and current trends
3. **Mixologist Agent** - Creates unique cocktail recipes and searches existing recipes for inspiration
4. **Calculator Agent** - Handles recipe mathematics and scaling

### Key Features

- **Multi-Agent Orchestration:** Coordinates specialized agents for comprehensive cocktail creation
- **Vision Analysis:** Analyzes images to extract colors, mood, and atmosphere for cocktail inspiration
- **Cultural Context:** Incorporates character styles, cultural references, and current trends
- **Professional Mixology:** Follows professional cocktail creation standards and techniques
- **Mathematical Precision:** Accurate recipe scaling and alcohol content calculations
- **Retrieval-Augmented Generation (RAG):** Leverages advanced RAG technology
  for comprehensive cocktail knowledge
- **Internet Search:** Finds current trends and cultural references
- **Creative Innovation:** Generates unique, original cocktail recipes

## Setup and Installation Instructions

### Prerequisites

- **Cloud Account:** You need a cloud account with AI services access.
- **Python 3.9+:** Ensure you have Python 3.9 or a later version installed.
- **Poetry:** Install Poetry by following the instructions on the official Poetry website: [https://python-poetry.org/docs/](https://python-poetry.org/docs/)
- **Git:** Ensure you have git installed.

### Project Setup with Poetry

1.  **Clone the Repository:**

    ```bash
    git clone <your-repository-url>
    cd bar-agent
    ```

2.  **Install Dependencies with Poetry:**

    ```bash
    poetry install
    ```

    This command reads the `pyproject.toml` file and installs all the necessary dependencies into a virtual environment managed by Poetry.

3.  **Activate the Poetry Shell:**

    ```bash
    poetry env activate
    ```

    This activates the virtual environment, allowing you to run commands within the project's environment.
    Make sure the environment is active. If not, you can also activate it through

    ```bash
    source .venv/bin/activate
    ```

4.  **Set up Environment Variables:**
    Copy the example environment file and configure your settings:

    ```bash
    cp env.example .env
    ```

    Edit your `.env` file with the following required variables:

    ```bash
    # Required
    GOOGLE_CLOUD_PROJECT=your-project-id
    GOOGLE_CLOUD_LOCATION=us-central1
    RAG_CORPUS=projects/123/locations/us-central1/ragCorpora/456
    ```

    **Optional Model Configuration:**
    You can customize which AI models each agent uses by setting these variables:

    ```bash
    # Optional - customize models for each agent
    ORCHESTRATOR_MODEL=gemini-2.5-flash
    VISION_ANALYZER_MODEL=gemini-2.5-flash
    INSPIRATION_SEARCH_MODEL=gemini-2.5-flash
    MIXOLOGIST_MODEL=gemini-2.5-flash
    CALCULATOR_MODEL=gemini-2.5-flash
    ```

    See `ENVIRONMENT_VARIABLES.md` for detailed model recommendations and configuration options.

5.  **Setup Corpus:**
    If you have an existing corpus in your RAG system, please set corpus information in your .env file. For example: RAG_CORPUS='projects/123/locations/us-central1/ragCorpora/456'.

    If you don't have a corpus setup yet, please follow "How to upload cocktail knowledge to your RAG corpus" section. The `prepare_corpus_and_data.py` script will automatically create a corpus (if needed) and update the `RAG_CORPUS` variable in your `.env` file with the resource name of the created or retrieved corpus.

#### How to upload cocktail knowledge to your RAG corpus

The `bartender/shared_libraries/prepare_corpus_and_data.py` script helps you set up a RAG corpus and upload cocktail knowledge documents. By default, it's configured to create a professional cocktail knowledge base.

1.  **Authenticate with your cloud account:**

    ```bash
    gcloud auth application-default login
    ```

2.  **Set up environment variables in your `.env` file:**
    Ensure your `.env` file (copied from `.env.example`) has the following variables set:

    ```
    GOOGLE_CLOUD_PROJECT=your-project-id
    GOOGLE_CLOUD_LOCATION=your-location  # e.g., us-central1
    ```

3.  **Configure and run the preparation script:**
    - **To upload cocktail recipes from a URL:**
      a. Open the `bartender/shared_libraries/prepare_corpus_and_data.py` file.
      b. Modify the following variables at the top of the script:

      ```python
      # --- Please fill in your configurations ---
      # ... project and location are read from .env ...
      CORPUS_DISPLAY_NAME = "Professional_Cocktail_Knowledge_Base"  # Already set
      CORPUS_DESCRIPTION = "Comprehensive cocktail recipes, techniques, and mixology knowledge"  # Already set
      PDF_URL = "https://path/to/your/cocktail-recipes.pdf"  # URL to YOUR cocktail document
      PDF_FILENAME = "cocktail-recipes.pdf"  # Name for the file in the corpus
      # --- Start of the script ---
      ```

      c. Run the script:

      ```bash
      python bartender/shared_libraries/prepare_corpus_and_data.py
      ```

    - **To upload local cocktail recipe files:**
      a. Open the `bartender/shared_libraries/prepare_corpus_and_data.py` file.
      b. Modify the `main()` function at the bottom of the script to directly call `upload_pdf_to_corpus` with your local file details:

      ```python
      def main():
        initialize_vertex_ai()
        corpus = create_or_get_corpus() # Uses CORPUS_DISPLAY_NAME & CORPUS_DESCRIPTION

        # Upload your local cocktail recipe file to the corpus
        local_file_path = "/path/to/your/cocktail-recipes.pdf" # Set the correct path
        display_name = "Professional_Cocktail_Recipes.pdf" # Set the desired display name
        description = "Comprehensive collection of professional cocktail recipes and techniques" # Set the description

        # Ensure the file exists before uploading
        if os.path.exists(local_file_path):
            upload_pdf_to_corpus(
                corpus_name=corpus.name,
                pdf_path=local_file_path,
                display_name=display_name,
                description=description
            )
        else:
            print(f"Error: Local file not found at {local_file_path}")

        # List all files in the corpus
        list_corpus_files(corpus_name=corpus.name)
      ```

      c. Run the script:

      ```bash
      python bartender/shared_libraries/prepare_corpus_and_data.py
      ```

**Recommended cocktail knowledge sources:**

- Professional mixology books (PDF format)
- Cocktail recipe databases
- Bartending technique guides
- Historical cocktail documentation
- Modern mixology trends and innovations

More details about managing data in RAG systems can be found in the
[official documentation page](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-quickstart).

## Running the Agent

You can run the agent using the following commands from the root project directory:

1.  Run agent in CLI:

    ```bash
    adk run bartender
    ```

2.  Run agent with Web UI:
    ```bash
    adk web
    ```
    Select the bartender agent from the dropdown

### Example Interactions

Here are examples of how users might interact with the Professional Bartender Agent System:

**Example 1: Character-Style Cocktail Creation**

User: Create a cocktail in the style of Tony Stark (Iron Man) - technological, sophisticated, and innovative

Agent: I'll create a cocktail inspired by Tony Stark's character. Let me search for inspiration about his style and then create a unique recipe.

_[Orchestrator coordinates: Inspiration Search Agent → Mixologist Agent]_

**"Arc Reactor" Cocktail**

- 2 oz Premium Bourbon (representing sophistication)
- 0.5 oz Blue Curaçao (for the arc reactor blue glow)
- 0.25 oz Gold Liqueur (for the luxurious tech aesthetic)
- 0.5 oz Fresh Lemon Juice (for the sharp, innovative edge)
- 2 dashes Orange Bitters
- Gold edible glitter for garnish

**Example 2: Image-Based Cocktail Creation**

User: I have an image of a sunset over the ocean with warm orange and pink colors. Create a cocktail that captures this mood.

Agent: Let me analyze the visual elements and create a cocktail that captures the sunset's warm, romantic atmosphere.

_[Orchestrator coordinates: Vision Analyzer Agent → Mixologist Agent]_

**"Sunset Serenade" Cocktail**

- 1.5 oz Tequila Blanco
- 1 oz Fresh Orange Juice
- 0.5 oz Pomegranate Juice (for the pink tones)
- 0.25 oz Grenadine (for the warm orange gradient)
- 0.5 oz Fresh Lime Juice
- Orange slice and pomegranate seeds for garnish

**Example 3: Recipe Scaling**

User: Scale this Margarita recipe to serve 15 people for a party.

Agent: I'll help you scale the Margarita recipe for your party.

_[Orchestrator coordinates: Mixologist Agent → Calculator Agent]_

**Scaled Margarita Recipe (15 servings):**

- 22.5 oz Tequila Blanco (1.5 oz × 15)
- 15 oz Fresh Lime Juice (1 oz × 15)
- 7.5 oz Triple Sec (0.5 oz × 15)
- 3.75 oz Simple Syrup (0.25 oz × 15)
- Salt for rimming glasses

## Evaluating the Agent

The evaluation can be run from the `eval` directory using
the `pytest` module:

```
poetry run pytest eval
```

### Evaluation Process

The evaluation framework consists of three key components:

1. **test_eval.py**: The main test script that orchestrates the evaluation process. It uses the `AgentEvaluator` from Google ADK to run the agent against a test dataset and assess its performance based on predefined criteria.

2. **conversation.test.json**: Contains a sequence of test cases structured as a conversation. Each test case includes:
   - A user query (e.g., questions about Alphabet's 10-K report)
   - Expected tool usage (which tools the agent should call and with what parameters)
   - Reference answers (ideal responses the agent should provide)

3. **test_config.json**: Defines evaluation criteria and thresholds:
   - `tool_trajectory_avg_score`: Measures how well the agent uses the appropriate tools
   - `response_match_score`: Measures how closely the agent's responses match the reference answers

When you run the evaluation, the system:

1. Loads the test cases from conversation.test.json
2. Sends each query to the agent
3. Compares the agent's tool usage against expected tool usage
4. Compares the agent's responses against reference answers
5. Calculates scores based on the criteria in test_config.json

This evaluation helps ensure the agent correctly leverages the RAG capabilities to retrieve relevant information and generates accurate responses with proper citations.

## Deploying the Agent

The Agent can be deployed to Vertex AI Agent Engine using the following
commands:

```
python deployment/deploy.py
```

After deploying the agent, you'll be able to read the following INFO log message:

```
Deployed agent to Vertex AI Agent Engine successfully, resource name: projects/<PROJECT_NUMBER>/locations/us-central1/reasoningEngines/<AGENT_ENGINE_ID>
```

Please note your Agent Engine resource name and update `.env` file accordingly as this is crucial for testing the remote agent.

You may also modify the deployment script for your use cases.

## Testing the deployed agent

After deploying the agent, follow these steps to test it:

1. **Update Environment Variables:**
   - Open your `.env` file.
   - The `AGENT_ENGINE_ID` should have been automatically updated by the `deployment/deploy.py` script when you deployed the agent. Verify that it is set correctly:
     ```
     AGENT_ENGINE_ID=projects/<PROJECT_NUMBER>/locations/us-central1/reasoningEngines/<AGENT_ENGINE_ID>
     ```

2. **Grant RAG Corpus Access Permissions:**
   - Ensure your `.env` file has the following variables set correctly:
     ```
     GOOGLE_CLOUD_PROJECT=your-project-id
     RAG_CORPUS=projects/<project-number>/locations/us-central1/ragCorpora/<corpus-id>
     ```
   - Run the permissions script:
     ```bash
     chmod +x deployment/grant_permissions.sh
     ./deployment/grant_permissions.sh
     ```
     This script will:
   - Read the environment variables from your `.env` file
   - Create a custom role with RAG Corpus query permissions
   - Grant the necessary permissions to the AI Platform Reasoning Engine Service Agent

3. **Test the Remote Agent:**
   - Run the test script:
     ```bash
     python deployment/run.py
     ```
     This script will:
   - Connect to your deployed agent
   - Send a series of test queries
   - Display the agent's responses with proper formatting

The test script includes example queries about Alphabet's 10-K report. You can modify the queries in `deployment/run.py` to test different aspects of your deployed agent.

## Customization

### Model Configuration

The system allows you to customize which AI models each agent uses through environment variables. This gives you control over performance, cost, and quality trade-offs.

**Quick Setup:**

```bash
# Copy the example configuration
cp env.example .env

# Edit .env to customize models
ORCHESTRATOR_MODEL=gemini-2.5-pro
VISION_ANALYZER_MODEL=gemini-2.5-flash
MIXOLOGIST_MODEL=gemini-2.5-pro
```

**Model Recommendations:**

- **Production**: Use `gemini-2.5-pro` for creative tasks, `gemini-2.5-flash` for vision and calculations
- **Development**: Use `gemini-2.5-flash` for all agents (cost-effective)
- **Maximum Quality**: Use `gemini-2.5-pro` for all agents

See `ENVIRONMENT_VARIABLES.md` for detailed model capabilities and recommendations.

### Customize Agent Instructions

You can customize system instructions for each agent by modifying the prompt functions in `bartender/prompts.py`:

- `get_orchestrator_instructions()` - Main coordinator behavior
- `get_vision_analyzer_instructions()` - Image analysis behavior
- `get_inspiration_search_instructions()` - Cultural reference search
- `get_mixologist_instructions()` - Recipe creation and search behavior
- `get_calculator_instructions()` - Mathematical operations

### Customize RAG Engine

You can read more about [official RAG Engine documentation](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-quickstart) for more details on customizing corpora and data.

### Plug-in other retrieval sources

You can also integrate your preferred retrieval sources to enhance the agent's
capabilities. For instance, you can seamlessly replace or augment the existing
RAG retrieval tool with any other retrieval mechanism. This flexibility allows you to tailor the agent to
your specific data sources and retrieval requirements.

## License

This project is licensed under the Apache License 2.0. See the LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For support and questions, please open an issue in the repository.
