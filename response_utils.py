from datetime import datetime, timezone
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder


def build_response(status_code: int, message: str, error, data, path: str):
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    content = {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": jsonable_encoder(data),
        "path": path,
        "timestamp": timestamp,
    }
    return JSONResponse(status_code=status_code, content=content)
