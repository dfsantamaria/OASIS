import pytest
from oasis.cli import main


def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    captured = capsys.readouterr()
    assert "OASIS is running." in captured.out
