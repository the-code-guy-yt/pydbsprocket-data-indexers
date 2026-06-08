from data.sample_data import channel_data
from pydbsprocket.data_indexers.data_reader import DataReader

reader = DataReader(data=channel_data, data_type_name='yt videos')
sep = '-'*60

print(f'{sep}\n Dot Convention\n{sep}')

for row in reader:
    print(f'{row.title} - {row.views}')

print(f'{sep}\n Get Item Convention\n{sep}')
for row in reader:
    print(f'{row['title']} - {row['views']}')

print(f'{sep}\n As json\n{sep}')
print(reader.to_json(indent=4))
