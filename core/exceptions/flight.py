from core.exceptions import CustomException

class FlightAPIError(CustomException):
    """Exception for flight API errors."""
    code = 400
    error_code = "FLIGHT__API_ERROR"
    message = "An error occurred while fetching flight data."

class FlightNotFoundException(CustomException):
    """Exception for cases where the requested flight data is not found."""
    code = 404
    error_code = "FLIGHT__NOT_FOUND"
    message = "Flight data not found."
