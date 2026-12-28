from app import add_entry, read_entries


def test_diary_that_does_not_exist(tmp_path):
    assert read_entries(tmp_path / "diary.txt") == []


def test_save_one_entry(tmp_path):
    path = tmp_path / "diary.txt"
    add_entry(path, "Rain all day")
    assert path.read_text(encoding="utf-8") == "Rain all day\n"


def test_entries_keep_their_order(tmp_path):
    path = tmp_path / "diary.txt"
    add_entry(path, "Monday")
    add_entry(path, "Tuesday")
    assert read_entries(path) == ["Monday", "Tuesday"]


def test_read_a_file_written_by_hand(tmp_path):
    path = tmp_path / "diary.txt"
    path.write_text("One\nTwo\n", encoding="utf-8")
    assert read_entries(path) == ["One", "Two"]
