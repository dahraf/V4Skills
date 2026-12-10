# Runs the read-only V4Skills MCP server over stdio (used by MCP directories such as Glama).
# Uses the committed index; needs no network, keys or database.
FROM python:3.12-slim
WORKDIR /app
COPY plugin/server ./plugin/server
COPY index/index.json ./index/index.json
RUN useradd --create-home app
USER app
ENTRYPOINT ["python3", "plugin/server/mcp_server.py"]
