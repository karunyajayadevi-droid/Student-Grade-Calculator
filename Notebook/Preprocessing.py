import pandas as pd
data = pd.read_csv("Dataset/students.csv")
print(data)
data["Total"] = (
    data["Tamil"] +
    data["English"] +
    data["Maths"] +
    data["Science"] +
    data["Social"]
)
data["Average"] = data["Total"] / 5
def grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

data["Grade"] = data["Average"].apply(grade)
print(data)
data.to_csv("Dataset/result.csv", index=False)

print("Result saved successfully.")
