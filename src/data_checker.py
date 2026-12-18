import eesyapi
import pandas as pd



publications = eesyapi.get_publications()

publication_id = []

## Get the id of each publication for metadata retrieval
for i in range(len(publications)):
    publication = publications[i]
    publication_id.append(publication['id'])

    print(i + 1)

print("Publication IDs retrieved")

id_for_meta = []
indicators = pd.DataFrame(columns=['col_id', 'col_name', 'label'])
metadata = []

## Get the metadata for each publication using the id
for i in range(len(publication_id)):
    publication = eesyapi.get_data_catalogue(publication_id[i])
    
    id_for_meta.append(publication[0]['id'])
    #extract metadata
    meta = eesyapi.get_meta(publication[0]['id'])
    
# This bit creates a list of lists of the indicators
    metadata.append(meta['indicators'])
    # This alternative creates a single data frame of 3 cols x 401 rows instead:
    indicators = pd.concat([indicators, pd.DataFrame(meta['indicators'])], ignore_index=True)

print(indicators)

for i in range(len(metadata)):
    print(metadata[i])
    print("#" * 50)


df = pd.DataFrame(metadata)
print(df.iloc[0])

print(df)