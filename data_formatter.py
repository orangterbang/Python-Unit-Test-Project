#Get Both Checked and Original Data and Combine to Make a Nested Dictionary
class DataFormatter(object):
    def __init__(self, originalData, checkedData):
        self.__oriData = originalData
        self.__cData = checkedData

        self.__data = self.Finalize()

    def Finalize(self):
        d = {}

        for key in self.__oriData:
            sub = {"Result":self.__oriData[key], "Status":self.__cData[key]}

            d[key] = sub

        return d


    def getData(self):
        return self.__data