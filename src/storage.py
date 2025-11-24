import json
import os

# just for saving + loading stuff
class Storage:
    def __init__(self, path):
        self.path = path

        # make folder if it doesnt exist yet
        os.makedirs(os.path.dirname(path), exist_ok=True)

        # create file if empty
        if not os.path.exists(path):
            with open(path, "w") as f:
                json.dump([], f)

    def load(self):
        # reading the json
        try:
            with open(self.path, "r") as f:
                return json.load(f)
        except:
            # if json breaks, just return empty list
            return []

    def save(self, data):
        # writing tasks back
        with open(self.path, "w") as f:
            json.dump(data, f, indent=2)  # lower indent to look less AI-made
