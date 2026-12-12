# Install Python

Download it from https://www.python.org/downloads/

# Install uv

## mac / linux

curl -LsSf https://astral.sh/uv/install.sh | sh

## Windows

powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"


uv run python generate_access_token.py

uv run python main.py dashboard

uv run python main.py analyze

uv run python main.py buy --quantity 2 --type intra

uv run python main.py buy --quantity 2 --type longterm

uv run python main.py sell OLAELEC 2 --type intra

uv run python main.py sell OLAELEC 2 --type longterm
