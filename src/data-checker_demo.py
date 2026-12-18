# Only really need if you've not already installed eesyapi in your 
# current virtual environment (or you want to update it).
# import pip
# pip.main(['install', 'git+https://github.com/dfe-analytical-services/eesyapi.py.git'])

import eesyapi
import pandas as pd

publications = eesyapi.get_publications()
print(publications)
dataset_ids = []
for i in range(len(publications)):
    print("Querying publication ID: ",publications[i]["id"])
    datasets = eesyapi.get_data_catalogue(publications[i]["id"])
    for j in range(len(datasets)):
        dataset_ids.append((publications[i]["title"], datasets[j]["title"], datasets[j]["id"]))

print("List of all dataset IDs (with dataset name and publication name):")
print(dataset_ids)

metadata = []
for i in range(len(dataset_ids)):
    temp_metadata = eesyapi.get_meta(dataset_ids[i][2])
    print(i+1)
    """print(" ")
    print("Metadata for dataset ID: ",dataset_ids[i][2])
    print(temp_metadata['indicators'])"""
    metadata.append(temp_metadata)

df = pd.DataFrame(metadata)
print("Pandas Dataframe:")
for i in range(len(df)):
    print(df.iloc[i])
    print("#" * 50)