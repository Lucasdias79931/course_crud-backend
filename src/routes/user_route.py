from flask import Blueprint, request, jsonify
from ..services.user_service import User_Service
from ..DTO.user_dto import User_save

user_bp = Blueprint("user", __name__)
service = User_Service()


@user_bp.route("/users", methods=["POST"])
def create_user():
    try:
        if not data:
            return jsonify({"Error": "Request body is required"}), 400

        data = request.get_json()
        user_dto = User_save(**data)

        user = service.create_user(user_dto)

        return jsonify(user.model_dump()), 201

    except ValueError as e:
        return jsonify({"Error": str(e)}), 400

    except Exception:
        return jsonify({"Error": "Internal error"}), 500
