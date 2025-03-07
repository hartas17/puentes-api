from core.exceptions import CustomException

class DuplicateTopicException(CustomException):
    code = 400
    error_code = "TOPIC__DUPLICATE_TYPE"
    message = "duplicate type"


class TopicNotFoundException(CustomException):
    code = 404
    error_code = "TOPIC__NOT_FOUND"
    message = "topic not found"


class TaskNotFoundException(CustomException):
    code = 404
    error_code = "TASK__NOT_FOUND"
    message = "task not found"