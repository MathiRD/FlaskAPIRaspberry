from flask import Blueprint, request, jsonify
from app.services.data_service import DataService
from app.auth_middleware import require_auth

data_bp = Blueprint("data", __name__)


@data_bp.route("/", methods=["GET"])
@require_auth
def list_data():
    records = DataService().list_all()
    return jsonify(records), 200


@data_bp.route("/", methods=["POST"])
@require_auth
def create_data():
    body = request.get_json(silent=True) or {}
    value = body.get("data")
    try:
        record = DataService().add(value)
        return jsonify(record), 201
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@data_bp.route("/<int:record_id>", methods=["DELETE"])
@require_auth
def delete_data(record_id: int):
    try:
        DataService().remove(record_id)
        return jsonify({"message": f"Record {record_id} deleted."}), 200
    except LookupError as exc:
        return jsonify({"error": str(exc)}), 404
