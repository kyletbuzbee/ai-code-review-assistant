def legacy_function(data):
    result = []
    for item in data:
        if item > 0:
            result.append(item * 2)
    return result

import os

def read_config():
    config = {}
    with open("config.txt", "r") as f:
        for line in f:
            key, value = line.split("=", 1)
            config[key.strip()] = value.strip()
    return config

class BadClass:
    def __init__(self, value):
        self.value = value

    def get_value(self):
        return self.value

    def process(self):
        # High complexity branching
        if self.value > 10:
            if self.value > 20:
                if self.value > 30:
                    return self.value * 10
                else:
                    return self.value * 5
            else:
                if self.value > 15:
                    return self.value * 3
                else:
                    return self.value * 2
        else:
            if self.value > 5:
                return self.value * 1.5
            else:
                return self.value
