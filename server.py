"""Remote MCP Prompt Manager for Muse-compatible MCP clients."""
import os
import hmac
from starlette.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from mcp.server.fastmcp import FastMCP
from rewriter import rewrite_prompt, analyze_prompt

mcp = FastMCP(
    "Muse Prompt Manager",
    instructions="Tools for improving prompt clarity while preserving the user's intent.",
    host="0.0.0.0",
    port=int(os.getenv("PORT", "8000")),
    stateless_http=True,
    json_response=True,
)

@mcp.tool()
def improve_prompt(
    prompt: str,
    goal: str = "",
    audience: str = "",
    style: str = "clear",
    include_checklist: bool = True,
) -> str:
    """Rewrite a prompt into a clearer structure without changing its intent."""
    return rewrite_prompt(prompt, goal, audience, style, include_checklist)

@mcp.tool()
def prompt_health_check(prompt: str) -> dict:
    """Analyze prompt clarity and suggest useful missing details."""
    return analyze_prompt(prompt)

# Optional bearer-token authentication. Set MCP_API_TOKEN in deployment.
class BearerAuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        expected = os.getenv("MCP_API_TOKEN", "").strip()
        if expected:
            supplied = request.headers.get("authorization", "")
            valid = supplied.startswith("Bearer ") and hmac.compare_digest(
                supplied[7:], expected
            )
            if not valid:
                return JSONResponse({"error": "Unauthorized"}, status_code=401)
        return await call_next(request)

app = mcp.streamable_http_app()

async def health(request):
    from starlette.responses import JSONResponse
    return JSONResponse({"status": "ok", "service": "Muse Prompt Manager"})

app.add_route("/health", health, methods=["GET"])
app.add_middleware(BearerAuthMiddleware)
