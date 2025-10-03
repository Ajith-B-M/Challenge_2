import pandas as pd

def analyze():
    data = pd.read_csv("adult_dataset_1005.csv")

    # How many people of each race are represented in this dataset?
    print(data["race"].value_counts())

    # What is the average age of men?
    men = data[data["sex"] == "Male"]
    print(f"Average age of meens are : {men['age'].mean():.2f}")

    # What is the percentage of people who have a Bachelor's degree?
    bachelor_degree = data[data["education"] == "Bachelors"]
    print(f"Percentage of Bachelors degree holders are : {(len(bachelor_degree) / len(data)) * 100:.2f} %")

    # Advanced education
    adv_edu = data[data["education"].isin(["Bachelors", "Masters", "Doctorate"])]
    adv_edu_rich = adv_edu[adv_edu["salary"] == ">50K"]
    print(f"Percentage of people with advanced education (Bachelors, Masters, or Doctorate) make more than 50K are : {(len(adv_edu_rich) / len(adv_edu)) * 100:.2f} %")

    # Not advanced education
    not_adv_edu = data[~data["education"].isin(["Bachelors", "Masters", "Doctorate"])]
    not_adv_edu_rich = not_adv_edu[not_adv_edu["salary"] == ">50K"]
    print(f"Percentage of people without advanced education make more than 50K are : {(len(not_adv_edu_rich) / len(not_adv_edu)) * 100:.2f} %")

    # Minimum hours
    minimum = data["hours-per-week"].min()
    print(f"The minimum number of hours a person works per week is : {minimum}")

    # Percentage of people who work minimum hours and earn >50K
    min_workers = data[data["hours-per-week"] == minimum]
    rich_min_workers = min_workers[min_workers["salary"] == ">50K"]
    print(f"Percentage of the people who work the minimum number of hours per week have a salary of more than 50K is {(len(rich_min_workers) / len(min_workers)) * 100:.2f} %")

    # Highest earning country
    earn_more = data[data["salary"] == ">50K"]
    country_counts = data["native-country"].value_counts()
    rich_country_counts = earn_more["native-country"].value_counts()
    percentage = (rich_country_counts / country_counts) * 100
    print(f"The country : {percentage.idxmax()} has the highest percentage of peoples that earn >50K ({percentage.max():.2f}%)")

    # Most popular occupation in India for >50K earners
    occ_data = data[(data["native-country"] == "India") & (data["salary"] == ">50K")]
    occ_data1 = occ_data["occupation"].value_counts()
    print(occ_data1.idxmax())

    print(data.size)
