import pandas as pd
import io

def calculate_demographic_data(print_data=True):
    sample_data = """age,workclass,fnlwgt,education,education-num,marital-status,occupation,relationship,race,sex,capital-gain,capital-loss,hours-per-week,native-country,salary
39,State-gov,77516,Bachelors,13,Never-married,Adm-clerical,Not-in-family,White,Male,2174,0,40,United-States,<=50K
50,Self-emp-not-inc,83311,Bachelors,13,Married-civ-spouse,Exec-managerial,Husband,White,Male,0,0,13,United-States,<=50K
38,Private,215646,HS-grad,9,Divorced,Handlers-cleaners,Not-in-family,White,Male,0,0,40,United-States,<=50K
53,Private,234721,11th,7,Married-civ-spouse,Handlers-cleaners,Husband,Black,Male,0,0,40,United-States,<=50K
28,Private,338409,Bachelors,13,Married-civ-spouse,Prof-specialty,Wife,Black,Female,0,0,40,Cuba,<=50K"""

    df = pd.read_csv(io.StringIO(sample_data))

    race_count = df['race'].value_counts()

    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    percentage_bachelors = round((df['education'] == 'Bachelors').sum() / len(df) * 100, 1)

    #Percentage of higher education that is >50K
    advanced_edu = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education = df[advanced_edu]
    lower_education = df[~advanced_edu]

    higher_education_rich = round(
        (higher_education['salary'] == '>50K').sum() / len(higher_education) * 100, 1
    ) if len(higher_education) > 0 else 0.0

    #Percentage of low education >50K
    lower_education_rich = round(
        (lower_education['salary'] == '>50K').sum() / len(lower_education) * 100, 1
    ) if len(lower_education) > 0 else 0.0

    min_work_hours = df['hours-per-week'].min()

 
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round(
        (num_min_workers['salary'] == '>50K').sum() / len(num_min_workers) * 100, 1
    ) if len(num_min_workers) > 0 else 0.0

    #Countries with the highest percentage of >50K
    #Since none of the sample data is >50K, return None
    rich_df = df[df['salary'] == '>50K']
    if len(rich_df) > 0:
        country_rich = rich_df['native-country'].value_counts()
        country_total = df['native-country'].value_counts()
        country_percentage = (country_rich / country_total * 100).dropna().round(1)
        highest_earning_country = country_percentage.idxmax()
        highest_earning_country_percentage = country_percentage.max()
    else:
        highest_earning_country = None
        highest_earning_country_percentage = 0.0

    #Popular occupations >50K in India
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_rich['occupation'].value_counts().idxmax() if len(india_rich) > 0 else None

    if print_data:
        print("1. Jumlah tiap ras:\n", race_count)
        print("\n2. Rata-rata usia pria:", average_age_men)
        print(f"\n3. Persentase Bachelors: {percentage_bachelors}%")
        print(f"\n4. Persentase pendidikan tinggi yang >50K: {higher_education_rich}%")
        print(f"\n5. Persentase pendidikan rendah yang >50K: {lower_education_rich}%")
        print(f"\n6. Jam kerja minimum: {min_work_hours} jam/minggu")
        print(f"\n7. Persentase >50K dari pekerja jam minimum: {rich_percentage}%")
        print(f"\n8. Negara dengan % >50K tertinggi: {highest_earning_country} ({highest_earning_country_percentage}%)")
        print(f"\n9. Okupasi populer >50K di India: {top_IN_occupation}")

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }