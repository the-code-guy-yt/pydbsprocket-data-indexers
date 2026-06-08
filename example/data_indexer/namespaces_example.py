from pydbsprocket.data_indexers.namespaces import generate_header_globals
from data.sample_data import channel_data
import asyncio

yt_cols_title = yt_cols_views = 0 # Play nice with editor

async def print_vid_data():
    await generate_header_globals(
        headers=channel_data[0],
        module_global_ref=globals(),
        namespace='yt_cols_'
    )

    for row in channel_data[1:]:
        print(f'{row[yt_cols_title]} - {row[yt_cols_views]}')

loop = asyncio.new_event_loop()
loop.run_until_complete(print_vid_data())
loop.close()