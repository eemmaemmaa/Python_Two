
INTERCEPT = 0.001475
COEF_HIGH = -0.081957
COEF_CHG = -0.048148
COEF_LOW = -0.004488
COEF_LAST = 1.088238

MEAN_LAST = 248.230458
MEAN_HIGH = 250.871298
MEAN_LOW = 245.691680
MEAN_CHG = 0.190300

def app_count(high=MEAN_HIGH, low=MEAN_LOW, last=MEAN_LAST, chg=MEAN_CHG):
        count = INTERCEPT + (COEF_HIGH * high) \
        + (COEF_LOW * low) \
        + (COEF_LAST * last) \
        + (COEF_CHG * chg)
        return count

if __name__ == '__main__':
        last = float(input("what was the day's last? "))
        high = float(input("what was the day's high? "))
        low = float(input("What was the day's low? "))
        chg = float(input("What was the day's change? "))
        tomorrow = app_count(high=high, low=low, last=last, chg=chg)
        print(f"Tomrorow's Last Estimated to be: {tomorrow}")