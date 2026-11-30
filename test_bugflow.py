
def test_bugflow_project_name():
    project_name = "BugFlow"
    assert project_name == "BugFlow"


def test_python_version():
    import sys
    assert sys.version_info.major == 3
