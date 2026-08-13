def success_response(
    status_code: int,
    message: str,
    data=None
):
    return {
        "statusCode": status_code,
        "message": message,
        "data": data,
        "error": None
    }


def error_response(
    status_code: int,
    message: str,
    error: str
):
    return {
        "statusCode": status_code,
        "message": message,
        "data": None,
        "error": error
    }