"""spwa-skeleton app entry point.

Replace this file with your app. What's here already works:
  - Vue login/signup page served at /
  - POST /login, POST /register, GET /verify_email/{token} from spwa.identity
  - Bearer-token authentication (Authorization: Bearer <token>)
"""
from pathlib import Path

import os

from fastapi import Depends, FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from spwa import db, identity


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

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/", include_in_schema=False)
async def index():
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/hello")
async def hello(user=Depends(get_current_user)):
    """Example authenticated route — delete when you replace this file."""
    return {"hello": user["username"]}
