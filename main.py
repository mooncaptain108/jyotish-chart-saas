"""FastAPI application entry point for the Vedic Jyotish Chart API."""

import os
import subprocess

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from routers import chart, geocode, muhurta
from activity import ActivityLogger

app = FastAPI(
    title="Vedic Jyotish Chart API",
    description="Vedic astrology (Jyotish) birth chart calculation engine using Swiss Ephemeris.",
    version="1.0.0",
)

app.add_middleware(ActivityLogger)

# Include routers
app.include_router(chart.router)
app.include_router(geocode.router)
app.include_router(muhurta.router)

# Serve static frontend files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", include_in_schema=False)
def root():
    # no-cache = "revalidate every load" (not "never store"): without it,
    # browsers may heuristically reuse a stale index.html after a deploy and
    # run old code against new data. Revalidation is cheap -- the ETag turns
    # an unchanged page into a 304.
    return FileResponse("static/index.html", headers={"Cache-Control": "no-cache"})

def _build_info():
    """Image version + git commit of the running server. Docker images get
    them from ./bld (APP_VERSION / GIT_SHA env); the systemd dev server runs
    from the source tree, so it falls back to .image-version and git and is
    marked source="dev"."""
    ver = os.environ.get("APP_VERSION")
    if ver:
        return {"version": ver, "commit": os.environ.get("GIT_SHA", ""), "source": "docker"}
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, ".image-version")) as f:
            ver = f.read().strip() or "unknown"
    except OSError:
        ver = "unknown"
    try:
        sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=here,
                             capture_output=True, text=True, timeout=5).stdout.strip()
    except Exception:
        sha = ""
    return {"version": ver, "commit": sha, "source": "dev"}

BUILD_INFO = _build_info()

@app.get("/api/v1/version", tags=["system"])
def version():
    """Running build: image version, git commit, and source (docker|dev)."""
    # Dev: re-read each time -- --reload doesn't restart for commits or
    # ./bld bumps, so a startup snapshot would go stale.
    return BUILD_INFO if BUILD_INFO["source"] == "docker" else _build_info()

@app.get("/health", tags=["system"])
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}
