class FourDigitYearConverter:
    regex = "[0-9]{4}"

    def to_python(self, value):
        # Convert the captured string value to a Python integer
        return int(value)

    def to_url(self, value):
        # Convert the Python value back to a four-digit string for URL reversing
        return "%04d" % value