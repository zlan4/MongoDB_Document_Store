from pymongo import MongoClient

class DatabaseManager():
    def __init__(self, port_num, json_file, create_new):
        self.db_name = None
        self.myCollection = None
        self.port_num = port_num
        self.json_file = json_file
        self.create_new = create_new

    def connect(self):
        """Connects the database and collection"""
        try:
            client = MongoClient(f"mongodb://localhost:{self.port_num}/")
            self.db_name = client["291db"]
            if self.create_new:
                print("Creating new")
                self.db_name.drop_collection("articles")
            self.myCollection = self.db_name["articles"]
            print("Connection successful")
        except Exception as e:
            print(e)
            print("Connection failed")