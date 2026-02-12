def convertSecondsSinceMidnight(totalSecondsSinceMidnight):
    if (not isinstance(totalSecondsSinceMidnight, int)) or totalSecondsSinceMidnight < 0 or totalSecondsSinceMidnight >= 86400:
        return "Invalid input"
    else:
        totalHoursSinceMidnight = totalSecondsSinceMidnight // 3600
        remainingSecondsAfterHours = totalSecondsSinceMidnight % 3600
        totalMinutesAfterHours = remainingSecondsAfterHours // 60
        remainingSecondsAfterMinutes = remainingSecondsAfterHours % 60
        amOrPm = "AM" if totalHoursSinceMidnight < 12 else "PM"
        hourIn12HourFormat = totalHoursSinceMidnight % 12
        if hourIn12HourFormat == 0:
            hourIn12HourFormat = 12
        return f"{hourIn12HourFormat:02d}:{totalMinutesAfterHours:02d}:{remainingSecondsAfterMinutes:02d}:{amOrPm}"
print(convertSecondsSinceMidnight(1000))