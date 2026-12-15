# Changelog

## [0.1.1] - 2026-12-15

### Fixed
- Cap the `mcp` dependency below 2.0. mcp 2.x removed `mcp.server.fastmcp`, so fresh installs that resolved mcp 2.x failed at startup.

## [0.1.0] - 2026-04-06

### Added
- Initial MCP server for twfood.cc
- 6 AI-callable tools: search_products, get_daily_trades, get_weekly_trades, get_monthly_trades, get_yearly_trades, get_market_history
- REST connector with retry (HTTP GET)
- No-auth module (public API)
- LoopBack-style JSON filter query support
- Connection test script
- E2E test runner
- Claude Code integration (.mcp.json, CLAUDE.md)
