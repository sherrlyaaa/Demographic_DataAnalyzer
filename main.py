from demographic_data_analyzer import calculate_demographic_data
import pprint

result = calculate_demographic_data()
pprint.pprint(result, width=120, sort_dicts=False)