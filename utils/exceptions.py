from flask import jsonify
from werkzeug.exceptions import NotFound, MethodNotAllowed, HTTPException, BadRequest, InternalServerError
class APIException(Exception):

    status_code = 500
    error_code = "INTERNAL_SERVER_ERROR"

    def __init__(self, message):
        self.message = message
        super().__init__(message)


class ValidationException(APIException):

    status_code = 400
    error_code = "VALIDATION_ERROR"


class NotFoundException(APIException):

    status_code = 404
    error_code = "NOT_FOUND"


class ConflictException(APIException):

    status_code = 409
    error_code = "RESOURCE_CONFLICT"


class BusinessException(APIException):

    status_code = 422
    error_code = "BUSINESS_RULE_VIOLATION"

def register_error_handlers(app):
    """
    Register all global exception handlers.
    """

    @app.errorhandler(APIException)
    def handle_api_exception(error):
        return jsonify({
            "error": error.message,
            "code": error.error_code
        }), error.status_code

    @app.errorhandler(NotFound)
    def handle_404(error):
        return jsonify({
            "error": "Resource not found.",
            "code": "NOT_FOUND"
        }), 404

    @app.errorhandler(MethodNotAllowed)
    def handle_405(error):
        return jsonify({
            "error": "Method not allowed.",
            "code": "METHOD_NOT_ALLOWED"
        }), 405

    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        return jsonify({
            "error": error.description,
            "code": error.name.replace(" ", "_").upper()
        }), error.code

    @app.errorhandler(Exception)
    def handle_unexpected_exception(error):
        app.logger.exception("Unhandled Exception")

        return jsonify({
            "error": "An unexpected error occurred.",
            "code": "INTERNAL_SERVER_ERROR"
        }), 500