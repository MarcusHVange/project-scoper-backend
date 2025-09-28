set shell := ["cmd.exe", "/C"]

start:
    uv run uvicorn src.api.main:app

dev:
    uv run uvicorn src.api.main:app --reload