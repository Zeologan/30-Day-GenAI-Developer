
import time
from collections import defaultdict, deque
from threading import Lock

from fastapi import Depends, HTTPException, status

from app.dependencies import get_current_user


# Maximum 20 requests per user in 60 seconds.
MAX_REQUESTS = 20
TIME_WINDOW = 60

request_history = defaultdict(deque)
rate_limit_lock = Lock()


def enforce_rate_limit(
    current_user=Depends(get_current_user)
):
    user_id = current_user.id
    current_time = time.monotonic()

    with rate_limit_lock:
        requests = request_history[user_id]

        # Remove expired request timestamps.
        while (
            requests
            and current_time - requests[0] > TIME_WINDOW
        ):
            requests.popleft()

        if len(requests) >= MAX_REQUESTS:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Too many requests. Please try again later."
            )

        requests.append(current_time)
