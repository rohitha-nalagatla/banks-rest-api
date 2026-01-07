from app import create_app


def test_create_app_returns_flask():
    app = create_app()
    assert app is not None
    # blueprint should be registered by create_app
    assert 'api' in app.blueprints
