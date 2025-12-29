from app.utils import write_file, read_file


def test_read_write(tmp_path):
    p = tmp_path / "f.txt"
    write_file(str(p), "hello")
    assert read_file(str(p)) == "hello"
