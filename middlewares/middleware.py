import time
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response, JSONResponse

class ExecutionTimeMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        duration = round((time.perf_counter() - start) * 1000, 2)  # in milliseconds

        # If response is JSON, inject execution time
        if isinstance(response, JSONResponse) and isinstance(response.body, bytes):
            import json
            body = json.loads(response.body.decode())
            if isinstance(body, dict):
                body["execution_time_ms"] = duration
                return JSONResponse(content=body, status_code=response.status_code)

        return response
