import data_getter
import data_checker
import data_formatter
import result_output

#Generate Data
dataGenerator = data_getter.DataMaker()

dataGenerator.generateRandomData(10)

data = dataGenerator.getData()

#Check Success of Generated Data
failValue = 45
dataChecker = data_checker.ResultChecker(data, failValue)

dataChecker.PerformCheck()

checkedData = dataChecker.getCheckedData()

#--Test--
print("Weight Data:", end="\n")
for key, value in data.items():
    print(key, value)

print("\nChecked Data:", end="\n")
for key, value in checkedData.items():
    print(key, value)

#Finalize Data Format
formatter = data_formatter.DataFormatter(data, checkedData)

fData = formatter.getData()

#--Test--
print("\nFinalized Data:", end="\n")
for key, value in fData.items():
    print(key, value)

#Export Data To a File(txt or csv or any extension)
output = result_output.ResultOutputter(fData)

outputTexts = output.FormatLineOutputNested()
outputTexts.insert(0, str(f"Fail Value, {failValue}\n"))

output.WriteToFile(outputTexts, "Unit Test Result", ".csv")