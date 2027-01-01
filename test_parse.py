from parse import count_levels, main

def test_counts_each_level():
    lines = ["INFO a\n", "ERROR b\n", "INFO c\n"]
    assert count_levels(lines) == {"INFO": 2, "ERROR": 1}

def test_counts_level_blank_space():
    lines = ["INFO a\n", "  \n", "\n"]
    assert count_levels(lines) == {"INFO": 1}

def test_count_equals_same_type():
    lines = ["ERROR\n", "ERROR db\n"]
    assert count_levels(lines) == {"ERROR": 2}

def test_count_levels_space_in_log():
    lines = ["  INFO x\n"]
    assert count_levels(lines) == {"INFO": 1}

def test_count_levels_tab():
    lines = ["INFO\ta\n"]
    assert count_levels(lines) == {"INFO": 1}

def test_no_argument(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["logcount"])
    assert main() == 2
    assert capsys.readouterr().err == "usage: logcount\nlogcount: No path provided\n"

def test_missing_file(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["logcount", "nope.log"])
    assert main() == 1
    assert capsys.readouterr().err == "usage: logcount nope.log\nlogcount: cannot read nope.log: No such file or directory\n"

def test_argument_directory(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["logcount", "."])
    assert main() == 1
    assert capsys.readouterr().err == "usage: logcount .\nlogcount: cannot read '.': Is a directory: '.'\n"