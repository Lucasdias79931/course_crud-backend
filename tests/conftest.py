import pytest
from ..src.app import create_app
from ..src.models.database import db
from ..src.config.testing import TestingConfig

@pytest.fixture
def app():
    app = create_app(Config=TestingConfig)
    

    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()



@pytest.fixture
def session(app):
    return db.session