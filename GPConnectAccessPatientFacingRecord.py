#Test the GP PConnect Patient Facing Record API

import requests

sandboxurl="https://sandbox.api.service.nhs.uk/gp-connect/patient-facing/access-record-fhir/FHIR/STU3//Patient/$gpc.getstructuredrecord"

url='https://sandbox.api.service.nhs.uk/gp-connect/patient-facing/access-record-fhir/FHIR/STU3/documents/Patient/9000000009'

headers = {'accept': "application/fhir+json",
'content-type': "application/fhir+json",
'x-correlation-id': "11C46F5F-CDEF-4865-94B2-0EE0EDCC26DA",
'x-request-id': "60E0B220-8136-4CA5-AE46-1D97EF59D068",}

response = requests.get(url, headers=headers)
print(response)
json=response.json()
print(json)

#  Access the nested value
#    - 'entry' is a list, so we take the first item [0]
#    - 'resource' is a dictionary inside that item
#    - 'name' is a list within 'resource', so we take its first item [0]
#    - 'text' is the key we want from the final dictionary
name_text = json['entry'][0]['resource']['name'][0]['text']
phone = json['entry'][0]['resource']['telecom'][0]['value']
gender = json['entry'][0]['resource']['gender']
birth_date = json['entry'][0]['resource']['birthDate']


address_line_1 = post_code = json['entry'][0]['resource']['address'][0]['line'][0]
address_line_2 = post_code = json['entry'][0]['resource']['address'][0]['line'][1]
city = json['entry'][0]['resource']['address'][0]['city']
district = json['entry'][0]['resource']['address'][0]['district']
post_code = json['entry'][0]['resource']['address'][0]['postalCode']

print(name_text, gender, birth_date, phone)
print(address_line_1)
print(address_line_2)
print(city)
print(district)
print(post_code)




                               


