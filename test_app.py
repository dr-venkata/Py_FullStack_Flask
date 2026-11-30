import tempfile
import app as application
def setup_function():
    tmp=tempfile.NamedTemporaryFile(delete=False); application.DB_PATH=tmp.name; application.init_db()
def test_health():
    r=application.app.test_client().get("/health"); assert r.status_code==200; assert r.json["status"]=="healthy"
def test_add_student():
    c=application.app.test_client(); r=c.post("/students",data={"name":"Demo Student","email":"demo@example.com","course":"Cloud"},follow_redirects=True)
    assert r.status_code == 200 and b"Cloud DevOps Student Portal" in r.data
def test_validation():
    r=application.app.test_client().post("/students",data={"name":"","email":"","course":""}); assert r.status_code==400
