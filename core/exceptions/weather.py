from core.exceptions import CustomException

class WeatherBadRequestException(CustomException):
    """Exception for bad requests (400 Bad Request)."""
    code = 400
    error_code = "WEATHER__BAD_REQUEST"
    message = "Invalid request parameters for weather API."

class WeatherUnauthorizedException(CustomException):
    """Exception for authentication errors (401 Unauthorized)."""
    code = 401
    error_code = "WEATHER__UNAUTHORIZED"
    message = "Unauthorized access to weather API."

class WeatherNotFoundException(CustomException):
    """Exception for cases where the requested data is not found (404 Not Found)."""
    code = 404
    error_code = "WEATHER__NOT_FOUND"
    message = "Requested weather data not found."

class WeatherAPIServiceException(CustomException):
    """Exception for internal service errors in the weather API (500 Internal Server Error)."""
    code = 500
    error_code = "WEATHER__SERVICE_ERROR"
    message = "Weather API encountered an internal error."

class WeatherInvalidLocationException(CustomException):
    """Exception for missing or invalid location parameters."""
    code = 400
    error_code = "WEATHER__INVALID_LOCATION"
    message = "Either (city and country) or (latitude and longitude) must be provided."


class GeolocationAPIError(CustomException):
    """Exception for geolocation API errors."""
    code = 400
    error_code = "GEOLOCATION__API_ERROR"
    message = "An error occurred while fetching geolocation data."

class GeolocationNotFoundException(CustomException):
    """Exception for cases where a location is not found."""
    code = 404
    error_code = "GEOLOCATION__NOT_FOUND"
    message = "Location not found in geolocation API."