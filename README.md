## pydbsprocket-data-indexers

Extends [pydbsprocket](https://github.com/the-code-guy-yt/pydbsprocket) with named field indexing for RefCursor data output.

## Why pydbsprocket-data-indexers?

pydbsprocket outputs RefCursor data as lists of tuples for maximum speed — all field lookups 
are via direct integer indexing. This is ideal for high-throughput pipelines but makes 
application code brittle and hard to maintain.

This package adds named field access without sacrificing the underlying tuple performance:

## Installation
pip
```bash
pip install git+https://github.com/the-code-guy-yt/pydbsprocket-data-indexers.git
```

uv
```bash
uv add git+https://github.com/the-code-guy-yt/pydbsprocket-data-indexers.git
```

### DataReader Class
- Supports dot notation (`row.title`) and key access (`row['title']`)
- Can output data as JSON or dictionary
- ~10x slower than direct indexing at 40M rows — negligible below 4k rows

### generate_header_globals (function)
- Injects namespaced integer index globals into a target module
- Thread and asyncio safe
- Negligible performance overhead vs direct indexing between 4k and 40M rows

> For performance benchmarks: https://youtu.be/afF7qtMborI

## Requirements

- Python >= 3.13
- pydbsprocket
- ujson >= 5.12.1

## Examples

### DataReader

```python
from pydbsprocket.data_indexers.data_reader import DataReader

reader = DataReader(data=channel_data, data_type_name='yt videos')

# Dot notation
for row in reader:
    print(f'{row.title} - {row.views}')

# Key access
for row in reader:
    print(f'{row["title"]} - {row["views"]}')

# JSON output
print(reader.to_json(indent=4))
```

### generate_header_globals

```python
from pydbsprocket.data_indexers.namespaces import generate_header_globals
import asyncio

yt_cols_title = yt_cols_views = 0  # satisfies editor type checking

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
```