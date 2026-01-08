from flask import Blueprint, request, jsonify
from ..services.user_service import User_Service
from ..DTO.user_dto import UserSave
from ..exeptions.userExeptions import CPFAlreadyExists
user_bp = Blueprint("user", __name__)
service = User_Service()


@user_bp.route("/users", methods=["POST"])
def create_user():
    try:
        

        data = request.get_json()
        if not data:
            return jsonify({"Error": "Request body is required"}), 400
        user_dto = UserSave(**data)
        
            
        user = service.create(user_dto)

        return jsonify(user.model_dump()), 201

    except ValueError as e:
        print(e)
        return jsonify({"Error": str(e)}), 400
    
    except CPFAlreadyExists as e:
        return jsonify({"Error": e.message}), 400
    except Exception:
        import traceback
        traceback.print_exc()
        return jsonify({"Error": "Internal error"}), 500

@user_bp.route('/users', methods=["PUT"])
def allUpdate():
    try:
        

        data = request.get_json()
        if not data:
            return jsonify({"Error": "Request body is required"}), 400
        user_dto = UserSave(**data)
        
            
        user = service.update(user_dto)

        return jsonify(user.model_dump()), 200

    except ValueError as e:
        print(e)
        return jsonify({"Error": str(e)}), 400
    
    except CPFAlreadyExists as e:
        return jsonify({"Error": e.message}), 400
    except Exception:
        import traceback
        traceback.print_exc()
        return jsonify({"Error": "Internal error"}), 500

@user_bp.route("/users", methods=["GET"])
def get_users():
    try:
        user_id = request.args.get("user_id")
        if user_id:
            user = service.get_by_id(user_id)
            if not user:
                return jsonify({"error": "User not found"}), 404
            return jsonify(user.model_dump()), 200
        else:
            users = service.get_all()
            return jsonify([u.model_dump() for u in users]), 200

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


@user_bp.route('/users', methods=['DELETE'])
def delete():
    try:
        

        data = request.get_json()
        if not data or not "cpf" in data:
            return jsonify({"Error": "Request cpf is required"}), 400
        cpf = data.get('cpf')
        
            
        service.delete(cpf=cpf)

        return jsonify({"message": "User deleted successfully"}), 200

    except ValueError as e:
        print(e)
        return jsonify({"Error": str(e)}), 400
    
    except Exception:
        return jsonify({"Error": "Internal error"}), 500