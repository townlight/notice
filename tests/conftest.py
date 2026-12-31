"""Configure test isolation for Townlight Notice tests."""

import os
import tempfile
from pathlib import Path

import pytest

os.environ.pop("TOWNLIGHT_PROFILE_ROOT", None)
os.environ.pop("TOWNLIGHT_NOTICE_WORKPAPER_DB_URL", None)
os.environ.pop("TOWNLIGHT_NOTICE_TRUSTED_WRITE_TOKEN", None)
os.environ.pop("TOWNLIGHT_NOTICE_PUBLIC_AGENTS_ENABLED", None)
os.environ.pop("TOWNLIGHT_NOTICE_AI_TRAINING_ALLOWED", None)
os.environ.pop("TOWNLIGHT_NOTICE_DELEGATED_AGENTS_ENABLED", None)
os.environ.pop("TOWNLIGHT_NOTICE_AGENT_RATE_LIMIT_PER_MINUTE", None)
os.environ["TOWNLIGHT_NOTICE_AGENT_ACCESS_PATH"] = str(
    Path(tempfile.gettempdir())
    / "townlight-agent-access"
    / f"townlight-notice-test-{os.getpid()}.json"
)
os.environ["TOWNLIGHT_NOTICE_TESTING"] = "1"

import townlight_notice.main as main_module


@pytest.fixture(autouse=True)
def _reset_public_rate_limiter():
    limiter = getattr(main_module.app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    yield
