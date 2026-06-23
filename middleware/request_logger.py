"""
Request logging middleware.

Logs every incoming request and its corresponding response
along with execution time.
"""

from datetime import datetime
import time

from flask import g, request


def register_request_logger(app):
    """
    Register request logging middleware.
    """

    @app.before_request
    def before_request():
        g.start_time = time.perf_counter()

    @app.after_request
    def after_request(response):
        elapsed_ms = (time.perf_counter() - g.start_time) * 1000

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log = (
            f"\n[{timestamp}]\n"
            f"{request.method} {request.path}\n"
            f"{response.status_code}\n"
            f"{elapsed_ms:.2f} ms\n"
        )

        app.logger.info(log)

        return response