from template import DataParser, CSVParser
from json_parser import JsonParser


if __name__ == '__main__':
    csv_parser = CSVParser()
    csv_parser._parse()


    json_parser = JsonParser()
    json_parser._parse()