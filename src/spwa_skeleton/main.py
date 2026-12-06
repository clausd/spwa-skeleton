"""spwa-skeleton app entry point.

Replace this file with your app. What's here already works:
  - Vue login/signup page served at /
  - POST /login, POST /register, GET /verify_email/{token} from spwa.identity
  - Bearer-token authentication (Authorization: Bearer <token>)
  - Personal API tokens for agents/scripts: GET/POST/DELETE /api-tokens
  - Installable as a PWA: /manifest.webmanifest + /sw.js (icons in static/icons/)
  - MCP endpoint for agents at /mcp: the tools in agent.py, auth with an API token
"""
from pathlib import Path

import os

from fastapi import Depends, FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from spwa import db, identity, mcp, pwa, tokens, web

from spwa_skeleton import agent


BASE_DIR = Path(__file__).resolve().parent.parent.parent
STATIC_DIR = BASE_DIR / "static"
EMAIL_TEMPLATE = BASE_DIR / "email_templates" / "verify_email.txt"

APP_DISPLAY_NAME = os.environ.get("SPWA_APP_NAME", "spwa-skeleton")
APP_URL = os.environ.get("SPWA_APP_DOMAIN") and f"https://{os.environ['SPWA_APP_DOMAIN']}"

engine, dialect = db.make_engine()
get_db = db.get_db_dependency(engine)
get_current_user = identity.get_current_user(get_db)

app = FastAPI(title=APP_DISPLAY_NAME)

app.include_router(identity.router(
    get_db, dialect,
    app_name=APP_DISPLAY_NAME,
    app_url=APP_URL or "",
    email_template=EMAIL_TEMPLATE if EMAIL_TEMPLATE.exists() else None,
))
app.include_router(tokens.router(get_db, dialect))
app.include_router(mcp.router(get_db, agent, name=APP_DISPLAY_NAME))
app.include_router(pwa.router(APP_DISPLAY_NAME, theme_color="#222222", background_color="#fafafa"))

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/", include_in_schema=False)
async def index():
    return FileResponse(str(STATIC_DIR / "index.html"))


# Plain def, not async def: anything that touches the db (get_current_user does)
# must run in the thread pool, or its queries block every other request.
@app.get("/hello")
def hello(user=Depends(get_current_user)):
    """Example authenticated route — delete when you replace this file."""
    return {"hello": user["username"]}


web.warn_async_db_routes(app, get_db)
