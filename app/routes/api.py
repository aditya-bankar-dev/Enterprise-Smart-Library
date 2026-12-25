from flask import Blueprint, request, jsonify
from app.services.library_service import LibraryService

api_bp = Blueprint("api", __name__)


@api_bp.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "UP",
        "service": "Smart Library Management System",
        "version": "1.0.0"
    })


@api_bp.route("/users", methods=["POST"])
def add_user():
    try:
        data = request.get_json()
        user = LibraryService.add_user(
            data["user_id"],
            data["name"],
            data["role"]
        )
        return jsonify(user), 201
    except (ValueError, KeyError, TypeError) as error:
        return jsonify({"error": str(error)}), 400


@api_bp.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    try:
        return jsonify(LibraryService.get_user(user_id))
    except ValueError as error:
        return jsonify({"error": str(error)}), 404


@api_bp.route("/books", methods=["GET"])
def get_books():
    keyword = request.args.get("search", "")
    return jsonify({"books": LibraryService.search_books(keyword)})


@api_bp.route("/books", methods=["POST"])
def add_book():
    try:
        data = request.get_json()
        book = LibraryService.add_book(
            data["book_id"],
            data["title"],
            data["author"],
            data["isbn"],
            int(data["copies"])
        )
        return jsonify(book), 201
    except (ValueError, KeyError, TypeError) as error:
        return jsonify({"error": str(error)}), 400


@api_bp.route("/borrow", methods=["POST"])
def borrow_book():
    try:
        data = request.get_json()
        loan = LibraryService.borrow_book(
            data["user_id"],
            data["book_id"]
        )
        return jsonify(loan), 201
    except (ValueError, KeyError, TypeError) as error:
        return jsonify({"error": str(error)}), 400


@api_bp.route("/return", methods=["POST"])
def return_book():
    try:
        data = request.get_json()
        loan = LibraryService.return_book(data["loan_id"])
        return jsonify(loan)
    except (ValueError, KeyError, TypeError) as error:
        return jsonify({"error": str(error)}), 400
@api_bp.route("/borrow/history", methods=["GET"])
def borrow_history():
    try:
        user_id = request.args.get("user_id")
        history = LibraryService.get_borrow_history(user_id)

        return jsonify({
            "total_records": len(history),
            "history": history
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 404
