#Perform Result Check of a Unit from a Dictionary of Data from Fail Value Condition
class DataChecker:
    def __init__(self, data = None):
        self._data = data

        self._checkedData = None

    def PerformCheck(self):
        pass

    def getOriginalData(self):
        return self._data

    def getCheckedData(self):
        return self._checkedData

class ResultChecker(DataChecker):
    def __init__(self, data, failValue = 30):
        super().__init__(data)
        self.__failValue = failValue

    def PerformCheck(self):
        d = {}
        for key in self._data:

            if self._data[key] <= self.__failValue:
                passValue = "Fail"
            else:
                passValue = "Pass"

            d[key] = passValue

        self._checkedData = d

    def getFailValue(self):
        return self.__failValue

#--Test--
'''
data = {"Unit1":100, "Unit2":25, "Unit3":30}
c = ResultChecker(data, 50)

c.PerformCheck()

d = c.getCheckedData()
for key,value in d.items():
    print(key,value)
'''