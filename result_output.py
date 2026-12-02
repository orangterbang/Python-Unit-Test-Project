#Write data result to a file(txt/csx)
class ResultOutputter(object):
    def __init__(self, data):
        self._data = data

    def FormatLineOutput(self):
        dataForm = []
        for key,value in self._data.items():
            line = str(f"{key}, {value}\n")

            dataForm.append(line)

        return dataForm

    def FormatLineOutputNested(self):
        dataForm = []
        for key,value in self._data.items():
            line = str(f"{key}, Result, {value["Result"]}\n , Status, {value["Status"]}\n")

            dataForm.append(line)

        return dataForm


    def WriteToFile(self, outputTexts, fileName = "Test Result", extension = ".txt"):
        with open(fileName + extension, "w", encoding="utf-8") as f:
            f.writelines(outputTexts)

    def ChangeData(self, data):
        self._data = data

#--Test--
'''
data = {"test1":11, "test2":3, "test4":54, "test10":100}

r = ResultOutputter(data)
r.WriteToFile("csx Test", ".csv")'''