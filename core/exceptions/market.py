from core.exceptions import CustomException

class MarketAPIError(CustomException):
    """Exception for market API errors."""
    code = 400
    error_code = "MARKET__API_ERROR"
    message = "An error occurred while fetching market data."

class MarketNotFoundException(CustomException):
    """Exception for cases where the requested market data is not found."""
    code = 404
    error_code = "MARKET__NOT_FOUND"
    message = "Market data not found."

class MarketBadRequestException(CustomException):
    """Exception for market API errors."""
    code = 400
    error_code = "MARKET__API_ERROR"
    message = "An error occurred while fetching market data."