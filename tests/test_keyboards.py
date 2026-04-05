from keyboards.main import back_main, library_pager, main_menu


def test_main_menu_has_buttons():
    kb = main_menu()
    assert len(kb.inline_keyboard) >= 6


def test_back_button_exists():
    kb = back_main()
    assert kb.inline_keyboard[0][0].text.startswith("⬅️")


def test_pager_next_prev():
    assert len(library_pager(0, True).inline_keyboard[0]) == 1
    assert len(library_pager(1, True).inline_keyboard[0]) == 2
