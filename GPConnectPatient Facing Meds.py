#Test the GP PConnect Patient Facing Record API

import requests

sandboxurl='https://sandbox.api.service.nhs.uk/gp-connect/patient-facing/access-record-fhir/FHIR/STU3//Patient/$gpc.getstructuredrecord'

url="https://sandbox.api.service.nhs.uk/gp-connect/patient-facing/prescriptions-management-fhir/FHIR/R4/Patient/9912003489/MedicationRequest?authoredon=eq2010-10-22&identifier=https%3A%2F%2Ffhir.nhs.uk%2FId%2Fprescription-order-number%7CCDT38E-Y765968-4FG3BQ&intent=plan&status=active"

headers = {'accept': "application/fhir+json",
'content-type': "application/fhir+json",
'x-correlation-id': "11C46F5F-CDEF-4865-94B2-0EE0EDCC26DA",
'x-request-id': "60E0B220-8136-4CA5-AE46-1D97EF59D068",}

response = requests.get(url, headers=headers)
print(response)
json=response.json()
print(json)


requester0 = json['entry'][0]['resource']['requester']['display']
requester1 = json['entry'][1]['resource']['requester']['display']
requester2 = json['entry'][2]['resource']['requester']['display']


med0 = json['entry'][0]['resource']['medicationCodeableConcept']['coding'][0]['display']
med1 = json['entry'][1]['resource']['medicationCodeableConcept']['coding'][0]['display']
med2 = json['entry'][2]['resource']['medicationCodeableConcept']['coding'][0]['display']

reqauthoredon0 = json['entry'][0]['resource']['authoredOn']
reqauthoredon1 = json['entry'][1]['resource']['authoredOn']
reqauthoredon2 = json['entry'][2]['resource']['authoredOn']

print(med0, 'Requested by', requester0, 'on', reqauthoredon0)
print(med1, 'Requested by', requester1, 'on', reqauthoredon1)
print(med2, 'Requested by', requester2, 'on', reqauthoredon2)

