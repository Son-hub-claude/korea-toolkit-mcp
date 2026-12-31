# packages: flask
# task: Flask REST API with blueprints and error handling
from flask import Blueprint, Flask, abort, jsonify, render_template_string, request

api = Blueprint("api", __name__, url_prefix="/api")
BOOKS = {1: {"title": "Dune"}}


@api.get("/books")
def list_books():
    q = request.args.get("q", "").lower()
    return jsonify([{"id": k, **v} for k, v in BOOKS.items() if q in v["title"].lower()])


@api.post("/books")
def add_book():
    data = request.get_json(silent=True) or {}
    if not data.get("title"):
        abort(400, description="title required")
    new_id = max(BOOKS, default=0) + 1
    BOOKS[new_id] = {"title": data["title"]}
    return {"id": new_id, **BOOKS[new_id]}, 201


@api.delete("/books/<int:book_id>")
def delete_book(book_id):
    if BOOKS.pop(book_id, None) is None:
        abort(404)
    return "", 204


def create_app():
    app = Flask(__name__)
    app.register_blueprint(api)

    @app.errorhandler(400)
    @app.errorhandler(404)
    def handle(err):
        return jsonify(error=err.description), err.code

    @app.get("/")
    def home():
        return render_template_string("<h1>{{ n }} books</h1>", n=len(BOOKS))

    return app


client = create_app().test_client()
print(client.get("/").data.decode())
print(client.post("/api/books", json={"title": "Emma"}).get_json())
print(client.post("/api/books", json={}).get_json())
print(client.get("/api/books?q=em").get_json())
print(client.delete("/api/books/1").status_code, client.delete("/api/books/9").status_code)
