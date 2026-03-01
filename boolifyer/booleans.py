class Booleans:

    TRUE_VALUES = [
        '1',
        'true',
        'yes',
        'y'
    ]

    @staticmethod
    def to_boolean(value):
        if isinstance(value, bool):
            return value

        if str(value).lower().strip() in Booleans.TRUE_VALUES:
            return True
        return False

    @staticmethod
    def is_true(value):
        return Booleans.to_boolean(value)

    @staticmethod
    def is_false(value):
        return not Booleans.to_boolean(value)
