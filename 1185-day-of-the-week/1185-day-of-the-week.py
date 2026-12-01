class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:



        days = ["Friday", "Saturday", "Sunday",
                "Monday", "Tuesday", "Wednesday", "Thursday"]

        total = 0

        # Count days in previous years
        for y in range(1971, year):
            if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
                total += 366
            else:
                total += 365

        # Days in each month
        months = [31, 28, 31, 30, 31, 30,
                  31, 31, 30, 31, 30, 31]

        # Check leap year
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
            months[1] = 29

        # Count previous months
        for m in range(month - 1):
            total += months[m]

        # Count previous days in current month
        total += day - 1

        return days[total % 7]

        