from pymongo import MongoClient

class DatabaseManager():
    def __init__(self, port_num, json_file):
        self.db_name = None
        self.myCollection = None
        self.port_num = port_num
        self.json_file = json_file

    def connect(self):
        try:
            client = MongoClient(f"mongodb://localhost:{self.port_num}/")
            self.db_name = client["291db"]
            self.db_name.drop_collection("articles")
            self.myCollection = self.db_name["articles"]
            print("Connection successful")
        except Exception as e:
            print(e)
            print("Connection failed")