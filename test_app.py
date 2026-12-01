from app import app 
def test_home():
    response = app.test_client().get("/")
    assert response.stutes_code ==200

def test_health():
    response = app.test_client().get("/health")
    assert response.stutes_code ==200