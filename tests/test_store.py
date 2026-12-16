from operator_app.store import Store

def test_store_roundtrip(tmp_path):
    store = Store(str(tmp_path / "test.sqlite3"))
    store.add_message("user", "hello")
    assert store.history() == [{"role": "user", "content": "hello"}]
