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
metadata = []

## Get the metadata for each publication using the id
for i in range(len(publication_id)):
    publication = eesyapi.get_data_catalogue(publication_id[i])
    
    id_for_meta.append(publication[0]['id'])
    #extract metadata
    meta = eesyapi.get_meta(publication[0]['id'])
    
    metadata.append(meta['indicators'])

for i in range(len(metadata)):
    print(metadata[i])
    print("#" * 50)


df = pd.DataFrame(metadata)
print(df.iloc[0])

print(df)