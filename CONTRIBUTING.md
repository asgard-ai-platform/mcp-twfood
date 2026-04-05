# Contributing

Thank you for contributing to MCP TWFood!

## Setup

```bash
git clone https://github.com/asgard-ai-platform/mcp-twfood.git
cd mcp-twfood
uv venv && source .venv/bin/activate
uv pip install -e .
```

## Adding a New Tool

1. **Edit** `tools/twfood_tools.py` (or create a new `tools/{domain}_tools.py`)
2. **Import helpers**: `from connectors.rest_client import api_get`
3. **Write the tool**:
   ```python
   from app import mcp
   from pydantic import Field

   @mcp.tool()
   def my_new_tool(
       item_code: str = Field(description="Product item code"),
   ) -> dict:
       """What this tool does — shown in MCP tools/list."""
       data = api_get("endpoint_key", params={...})
       return {"result": data}
   ```
4. **Register**: If you created a new module, add `import tools.{module}  # noqa: F401` in `mcp_server.py`
5. **Test**: Add a test case in `tests/test_all_tools.py`
6. **Verify**: Run `python tests/test_all_tools.py`

## Code Conventions

- English for code, docstrings, and tool descriptions
- Use connector helpers from `connectors/` — never call `requests` directly in tool functions
- All tools return `dict`
- Use Pydantic `Field()` for parameter descriptions
- Trade data tools use LoopBack-style JSON filter in query params

## Testing

All tests run against the live twfood.cc API (no credentials needed):
```bash
python scripts/auth/test_connection.py   # Validate connectivity
python tests/test_all_tools.py           # Run all tool tests
```

## Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/add-new-tool`
3. Make your changes
4. Run tests
5. Submit a PR with a clear description
