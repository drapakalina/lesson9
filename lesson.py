# import urllib.request
# import requests
#
# opener = urllib.request.build_opener()
#
# response = opener.open('https://httpbin.org/')
#
# print(response.read())
#
# resp = requests.get('https://httpbin.org/')
# print(resp.content)




import requests

res_parse_list = []
response = requests.get('https://coinmarketcap.com/')

# print(response.text)

response_text = response.text

response_parse = response_text.split("<span>")

for parse_elem_1 in response_parse:
    if parse_elem_1.startswith("$"):
        # print(parse_elem_1)
        for parse_elem_2 in parse_elem_1.split('</span>'):
            # print(parse_elem_2)
            if parse_elem_2.startswith("$") and parse_elem_2[1].isdigit():
                # print(parse_elem_2)
                res_parse_list.append(parse_elem_2)


bitcoin = res_parse_list[1]

bit = bitcoin.strip("$,")
print(bit)

bt = bit.replase(",","")
print(bt)

b = float(bt)
print(b)
print("Uah bitcoin prise = ", b * 43.5)



