#Class to generate simulation data at random
import random

class DataGetter:
    def __init__(self, data = None):
        self._data = data

    def getData(self):
        return self._data

class DataMaker(DataGetter):
    def generateRandomData(self, index, start = 1, end = 100):
        count = index

        d = {}
        try:
            for i in range(index):
                d["Unit" + str(i+1)] = random.randrange(start, end)

        except ValueError:
                print(f"Please Enter a Valid Range. Number Range Between {start} and {end} is Invalid.")    

        self._data = d

#--Test--
'''
sd = DataMaker()

sd.generateRandomData(10, 1, 100)

data = sd.getData()
for key, value in data.items():
    print(key,value)'''