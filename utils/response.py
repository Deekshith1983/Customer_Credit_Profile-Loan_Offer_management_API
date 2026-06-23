from flask import jsonify


def success(data=None, message=None, status=200):
    payload = {}

    if message:
        payload["message"] = message

    if data is not None:
        payload["data"] = data

    return jsonify(payload), status


def error(message, code, status):
    return jsonify({
        "error": message,
        "code": code
    }), status