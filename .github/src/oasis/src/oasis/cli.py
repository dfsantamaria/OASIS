import pytest
from oasis.cli import main


def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    captured = capsys.readouterr()
    assert "OASIS is running." in captured.out
def test_main(capsys):
    main()
    assert capsys.readouterr().out.strip() == "OASIS is running."
