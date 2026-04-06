from database import Database, Session


def test_db_session_and_stats(tmp_path):
    db = Database(str(tmp_path / "t.db"))
    db.init()
    db.upsert_session(Session(user_id=1, path="main", selected_service=""))
    s = db.get_session(1)
    assert s is not None
    assert s.path == "main"
    db.log_action(1, "main")
    users, top = db.summary()
    assert users == 1
    assert top[0][0] == "main"
