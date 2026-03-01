from boolifyer.booleans import Booleans


def test_booleans():
    
    msg = "-- TEST on native boolean values ----------------------------------"
    print(msg)
    msg = "Assert if is_true(True) is True"
    print(msg)
    assert Booleans.is_true(True) is True
    print("[OK]")

    msg = "Assert if is_true(True) is not False"
    print(msg)
    assert Booleans.is_true(True) is not False
    print("[OK]")

    msg = "Assert if is_false(False) is True"
    print(msg)
    assert Booleans.is_false(False) is True
    print("[OK]")

    msg = "Assert if is_false(False) is not False"
    print(msg)
    assert Booleans.is_false(False) is not False
    print("[OK]")

    msg = "Assert if is_true(False) is False"
    print(msg)
    assert Booleans.is_true(False) is False
    print("[OK]")

    msg = "Assert if is_true(False) is not True"
    print(msg)
    assert Booleans.is_true(False) is not True
    print("[OK]")

    msg = "Assert if is_false(True) is False"
    print(msg)
    assert Booleans.is_false(True) is False
    print("[OK]")

    msg = "Assert if is_false(True) is not True"
    print(msg)
    assert Booleans.is_false(True) is not True
    print("[OK]")

    msg = "-- TEST on string values ------------------------------------------"
    print(msg)
    for e in Booleans.TRUE_VALUES:

        msg = "Assert if is_true('{}') is True".format(e)
        print(msg)
        assert Booleans.is_true(e) is True
        print("[OK]")

        msg = "Assert if is_true('{}') is not False".format(e)
        print(msg)
        assert Booleans.is_true(e) is not False
        print("[OK]")

        msg = "Assert if is_false('{}') is False".format(e)
        print(msg)
        assert Booleans.is_false(e) is False
        print("[OK]")

        msg = "Assert if is_false('{}') is not True".format(e)
        print(msg)
        assert Booleans.is_false(e) is not True
        print("[OK]")

    msg = "Done! All test passed!"
    print(msg)