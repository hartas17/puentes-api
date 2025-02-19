from core.exceptions import CustomException

class SportAPIError(CustomException):
    """Exception for sport API errors."""
    code = 400
    error_code = "SPORT__API_ERROR"
    message = "An error occurred while fetching sport data."

class SportNotFoundException(CustomException):
    """Exception for cases where the requested sport data is not found."""
    code = 404
    error_code = "SPORT__NOT_FOUND"
    message = "Requested sport data not found."
