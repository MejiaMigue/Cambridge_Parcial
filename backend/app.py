from flask import Flask
from flask_cors import CORS
from flask_graphql import GraphQLView
from config import Config
from models import db
from schema import schema

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
CORS(app)

app.add_url_rule(
    '/graphql',
    view_func=GraphQLView.as_view('graphql', schema=schema, graphiql=True)
)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
