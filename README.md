# GenAI-2026-Handson

![Stars](https://img.shields.io/github/stars/kamathn-blr/GenAI-2026-Handson?style=flat) ![Top language](https://img.shields.io/github/languages/top/kamathn-blr/GenAI-2026-Handson) ![Last commit](https://img.shields.io/github/last-commit/kamathn-blr/GenAI-2026-Handson)

A hands-on Python project implementing an Airline Customer Support Assistant using the Google GenAI SDK and Gemini models.

## Overview

GenAI-2026-Handson is a command-line assistant designed to handle airline-related inquiries such as flights, tickets, baggage, check-ins, refunds, and cancellations. It filters user inputs against a defined set of keywords before routing queries to a Gemini model configured with strict system instructions and domain boundaries.

## Features

- **Keyword Filtering:** Validates incoming user queries against a predefined list of airline-related terms (e.g., flight, airport, ticket, baggage, refund) before generating responses.
- **Domain-Specific System Instructions:** Acts as an Airline Customer Support Assistant with rules to keep answers simple, helpful, and strictly restricted to airline queries.
- **Configurable Generation Parameters:** Utilizes `types.GenerateContentConfig` with a controlled temperature (`0.3`) and custom system instructions.

## Tech Stack

- **Python**
- **Google GenAI SDK** (`google-genai`)
- **python-dotenv**

## Getting Started

### Prerequisites

- Python (compatible with the requirements and packages)
- A Gemini API key

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/kamathn-blr/GenAI-2026-Handson.git
   cd GenAI-2026-Handson
   ```

2. Install the required dependencies:
   ```bash
   pip install -r "Module 7 - HandsOn/requirements.txt"
   ```

### Configuration

Create a `.env` file inside the `Module 7 - HandsOn/` directory (or set up your environment variables) to provide your Gemini API key.

| Environment Variable | Description |
| :--- | :--- |
| `GEMINI_API` | API key for authenticating with the Google GenAI service. |

### Running

Navigate to the module directory and run the main application script:

```bash
cd "Module 7 - HandsOn"
python main.py
```

## Usage

Once the application is running, interact with the assistant via the command line:

```text
__________AIRLINE SUPPORT__________
YOUR QUERY: What is the baggage allowance for economy class?
```

Type `exit` to terminate the session. Unrelated queries not containing allowed keywords will return:
```text
I AM UNABLE TO PROCESS
```

## Project Structure

```text
Module 7 - HandsOn/
├── .gitignore          # Git ignore file
├── main.py             # Main entry point containing bot logic and CLI loop
└── requirements.txt    # Python package dependencies
```

## Contributing

Contributions are welcome. Please open an issue or submit a pull request for improvements.

## License

No license was detected for this repository.
