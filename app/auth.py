import hashlib
import hmac
import time
from collections import defaultdict, deque
from datetime import datetime, timezone

from .config import get_settings


def key_id(header: str | None) -> str | None:
    """Zwraca skrót klucza (do rate limitu) albo None, gdy klucz niepoprawny/wygasły.
    Fail-closed: brak skonfigurowanego hasha => zawsze None."""
    s = get_settings()
    if not s.access_key_sha256:
        return None
    if datetime.now(timezone.utc) > s.expires_at:
        return None
    if not header or not header.startswith("Bearer "):
        return None
    digest = hashlib.sha256(header[7:].strip().encode()).hexdigest()
    if hmac.compare_digest(digest, s.access_key_sha256.strip().lower()):
        return digest[:16]
    return None


# Rate limit w pamięci procesu (best-effort na serverless; realny sufit kosztów = kredyt OpenAI)
_hits: dict[str, deque] = defaultdict(deque)


def rate_limit_ok(bucket: str) -> tuple[bool, int]:
    """(czy wolno, ile sekund czekać)."""
    limit = get_settings().rate_limit_per_min
    now = time.monotonic()
    if len(_hits) > 5000:  # ochrona pamięci
        _hits.clear()
    q = _hits[bucket]
    while q and now - q[0] > 60:
        q.popleft()
    if len(q) >= limit:
        return False, max(1, int(60 - (now - q[0])) + 1)
    q.append(now)
    return True, 0
