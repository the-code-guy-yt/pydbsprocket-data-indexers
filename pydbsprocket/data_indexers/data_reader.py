import ujson

class Row:
    
    def __init__(self, header_dict: dict, row: tuple):
        self._header_dict = header_dict
        self._row = row
    
    def __getitem__(self, item):
        try:
            return self._row[self._header_dict[item]]
        except KeyError:
            raise AttributeError(f'Specified Field "{item}" not found')
    
    def __getattr__(self, item):
        return self[item]
    
    def to_dict(self):
        return dict(zip(self._header_dict.keys(), self._row))

class DataReader:
    
    def __init__(self, data: list[tuple], data_type_name: str):
        self.__headers = data[0]
        self.__data = data[1:]
        self.row_count = len(self.__data)
        self.type_name = data_type_name
        self._header_dict = {header: idx for idx, header in enumerate(self.__headers)}

    def __iter__(self):
        for row in self.__data:
            yield Row(self._header_dict, row)
            
    def get_first_row(self) -> Row:
        return Row(self._header_dict, self.__data[0])
    
    def to_dict(self):
        payload = {
            'type': self.type_name,
            'row_count': self.row_count,
            'data': [dict(zip(self.__headers, row)) for row in self.__data]
        }
        
        return payload
    
    def to_json(self, indent: int = 2):
        return ujson.dumps(self.to_dict(), indent=indent)
    
    def __str__(self):
        return f'Data Reader of type "{self.type_name}" - Row Count: {self.row_count}'
