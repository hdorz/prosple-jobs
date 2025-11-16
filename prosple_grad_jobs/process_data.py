import json
import os
import datetime
from pytz import timezone


dateFormat = "%A %d-%B-%Y %H:%M:%S"

today = datetime.date.today()
# today = datetime.date(2025, 3, 29)
todayIso = today.isoformat()
dateFolder = f"{todayIso}"

numberOfFiles = len([file for file in os.listdir(dateFolder) if os.path.isfile(f"{dateFolder}/{file}")])

with open(f"{todayIso}-jobs.json", "w") as mainJobJsonFile:
    mainJobJsonList = []
    mainJobJsonListFinal = []
    for i in range(0, numberOfFiles):
        with open(f"{dateFolder}/{i}.json", "r", encoding="utf-8") as jobJson:
            data = json.load(jobJson)
            jobList = data["data"]["opportunitiesSearch"]["opportunities"]
            for job in jobList:
                jobObject = {}
                jobObject["employer"] = job["parentEmployer"]["title"]
                jobObject["title"] = job["title"]

                if job["applicationsCloseDate"] is not None:
                    closeDate = datetime.datetime.fromisoformat(job["applicationsCloseDate"]).astimezone(timezone("Australia/Melbourne"))
                    _cDate = datetime.date(closeDate.year, closeDate.month, closeDate.day)
                    closeTimeDelta = _cDate - today
                    jobObject["daysRemaining"] = closeTimeDelta.days
                    jobObject["applicationsCloseDate"] = str(closeDate.strftime(dateFormat))
                else:
                    jobObject["applicationsCloseDate"] = None

                if job["applicationsOpenDate"] is not None:
                    openDate = datetime.datetime.fromisoformat(job["applicationsOpenDate"]).astimezone(timezone("Australia/Melbourne"))
                    jobObject["applicationsOpenDate"] = str(openDate.strftime(dateFormat))
                else:
                    jobObject["applicationsOpenDate"] = None
                jobObject["minNumberVacancies"] = job["minNumberVacancies"]
                jobObject["maxNumberVacancies"] = job["maxNumberVacancies"]
                mainJobJsonList.append(jobObject)

    for job in mainJobJsonList:
        if job["applicationsCloseDate"] is not None:
            if job["daysRemaining"] >= 0:
                mainJobJsonListFinal.append(job)

    jobsDict = {"jobs": mainJobJsonListFinal}
    json.dump(jobsDict, mainJobJsonFile)


