def test_main(capsys):
    main()
    assert capsys.readouterr().out.strip() == "OASIS is running."
