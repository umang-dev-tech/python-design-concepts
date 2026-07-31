from template import DataParser

class JsonParser(DataParser):
    def _dataParser(self):
       print("Parse Json Data")


if __name__ == '__main__':
    json_data = JsonParser()
    json_data._parse()