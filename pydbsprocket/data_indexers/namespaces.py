from asyncio import Lock

__global_col_register = set()
__global_col_lock = Lock()

async def generate_header_globals(headers:tuple[str], namespace:str, module_global_ref: dict):
    
    if namespace not in __global_col_register:
        async with __global_col_lock:
            if namespace not in __global_col_register:
                __global_col_register.add(namespace)
                global_vars = {f'{namespace}{header}': idx for idx, header in enumerate(headers)}
                module_global_ref.update(global_vars)