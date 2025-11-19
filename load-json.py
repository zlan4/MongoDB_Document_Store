import sys
import json
import time
from DatabaseManager import DatabaseManager

def main():
    DBMAN.connect()
    load_json_file()

def load_json_file():
    """Reads the json file, divides it by the batch size and uploads it to the database in batches."""
    start_time = time.perf_counter()
    with open(DBMAN.json_file, "r") as f:
        data_lines = []
        line_count = 0 
        for line in f:
            if line:
                doc = json.loads(line)
                data_lines.append(doc)
                line_count += 1
                if line_count == 1000:
                    upload_to_db(data_lines)
                    data_lines = []
                    line_count = 0
    end_time = time.perf_counter()
    print("Time: ", round(end_time-start_time, 2))

def upload_to_db(batch_list):
    """Uploads the batch to the database."""
    DBMAN.myCollection.insert_many(batch_list)
    return

if __name__ == "__main__":
    if len(sys.argv) == 3:
        jsonFile = sys.argv[1]
        serverPort = int(sys.argv[2])
    DBMAN = DatabaseManager(serverPort, jsonFile, True)
    main()
    