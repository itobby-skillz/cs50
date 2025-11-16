from datetime import date
import re


class MinuteCalculator:
    def __init__(self, dob):
        self.valid_date = None
        self.dob = dob

    def get_dates_difference(self):
        timedelta = date.today() - self.valid_date
        return timedelta.days * 1440

    def validate(self, dob):
        try:
            if matches := re.search(r"^([1|2]\d{3})-(\d{1,2})-(\d{1,2})$", dob):
                year, month, day = matches.groups()
                self.valid_date = date(int(year), int(month), int(day))
                return True
            return False
        except (ValueError, OverflowError):
            return False

    @property
    def dob(self):
        return self._dob

    @dob.setter
    def dob(self, dob):
        if not self.validate(dob):
            raise ValueError("Invalid Date")
        self._dob = dob
