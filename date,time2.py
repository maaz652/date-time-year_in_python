import random
import time

def getRandomDate(startDate , endDate):
    print("printing random date between", startDate , "and" , endDate)
    randomGenerator = random.random()
    dateFormat = '%m/%d/%y'

    startTime = time.mktime(time.strptime(startDate , dateFormat))
    endTime = time.mktime(time.strptime(endDate , dateFormat))

    radomTime = startTime + randomGenerator * (endTime - startTime)
    randomDate = time.strftime(dateFormat , time.localtime(radomTime))
    return randomDate

print(getRandomDate("1/1/2020" , "12/31/2020"))