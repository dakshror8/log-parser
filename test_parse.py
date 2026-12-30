from parse import count_levels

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