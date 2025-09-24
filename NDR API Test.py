import requests

sandbox_url='https://sandbox.api.service.nhs.uk/national-document-repository/FHIR/R4/'

url='https://sandbox.api.service.nhs.uk/national-document-repository/FHIR/R4/16521000000101~f9ed81db-f90a-42d4-b7e4-d554d8f338fd'

NDRresponse = requests.get(url)

print(NDRresponse)

