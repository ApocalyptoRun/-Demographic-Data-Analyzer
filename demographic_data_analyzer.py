import pandas as pd

def calculate_demographic_data(print_data=True):
    url = "https://raw.githubusercontent.com/JakubPyt/Demographic_Data_Analyzer/main/adult.data.csv"

    # Read dataset (adjust path if needed)
    df = pd.read_csv(url, sep=";")

    # 1. How many people of each race are represented?
    race_count = df['race'].value_counts()

    # 2. Average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. Percentage with Bachelors
    percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

    # 4. Advanced education percentage earning >50K
    advanced_edu = ['Bachelors', 'Masters', 'Doctorate']
    adv_edu_mask = df['education'].isin(advanced_edu)
    high_salary_mask = df['salary'] == '>50K'
    percentage_adv_edu_rich = round((high_salary_mask[adv_edu_mask].mean()) * 100, 1)

    # 5. Non-advanced education percentage earning >50K
    no_adv_edu_mask = ~df['education'].isin(advanced_edu)
    percentage_no_adv_edu_rich = round((high_salary_mask[no_adv_edu_mask].mean()) * 100, 1)

    # 6. Minimum hours worked per week
    min_work_hours = df['hours-per-week'].min()

    # 7. Percentage of those working min hours earning >50K
    min_hours_mask = df['hours-per-week'] == min_work_hours
    rich_min_workers_percentage = round((high_salary_mask[min_hours_mask].mean()) * 100, 1)

    # 8. Country with highest percentage of rich
    country_high_counts = df[df['salary'] == '>50K']['native-country'].value_counts()
    country_total_counts = df['native-country'].value_counts()
    country_percentage = (country_high_counts / country_total_counts * 100).round(1)
    highest_earning_country = country_percentage.idxmax()
    highest_earning_country_percentage = country_percentage.max()

    # 9. Most popular occupation for >50K earners in India
    india_high_earners = df[(df['salary'] == '>50K') & (df['native-country'] == 'India')]
    top_IN_occupation = india_high_earners['occupation'].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Percentage with advanced education earning >50K:", percentage_adv_edu_rich)
        print("Percentage without advanced education earning >50K:", percentage_no_adv_edu_rich)
        print("Minimum work hours per week:", min_work_hours)
        print("Percentage of rich among those who work fewest hours:", rich_min_workers_percentage)
        print("Country with highest percentage of rich:", highest_earning_country)
        print("Highest percentage of rich people in country:", highest_earning_country_percentage)
        print("Top occupation in India for those earning >50K:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'percentage_adv_edu_rich': percentage_adv_edu_rich,
        'percentage_no_adv_edu_rich': percentage_no_adv_edu_rich,
        'min_work_hours': min_work_hours,
        'rich_min_workers_percentage': rich_min_workers_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
