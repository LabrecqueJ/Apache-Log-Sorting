import re
res_count={}
req_count={}
req_res={}

def is_greater_than(item, dict):
    max_key= 0
    max_value = 0
    for item in dict:
        if dict[item] > max_value:
            max_value = dict[item]
            max_key = item

    return max_value,max_key


file_one=open("log.txt","r")
for line in file_one:
    pattern=re.compile(r"^(.+) - -.+GET (.+) HTTP.*")
    data = re.findall(pattern, line)
    if len(data) > 0:
        req=data[0][0]
        res=data[0][1]
        if res in res_count:
            res_count[res] += 1
        else:
            res_count[res] = 1
        if req in req_count:
            req_count[req] += 1
        else:
            req_count[req] = 1

        if req in req_res:
            d = req_res[req]
            if res in d:
                d[res] += 1
            else:
                d[res]=1
        else:
            req_res[req]={res:1}

def greater_than_nested():
    maxkey=''
    maxvalue = 0
    maxresource=''
    for req in req_res:
        d=req_res[req]
        for res in d:
            if d[res]>maxvalue:
                maxvalue = d[res]
                maxresource = res
                maxkey = req
    return maxvalue, maxkey, maxresource
def summary():
    print('apache log summary report\n')
    print(f'the most requested resource was {is_greater_than(res, res_count)}\n')
    print(f"the biggest requester was {is_greater_than(req, req_count)}\n")
    print(f"the biggest resource by requester was {greater_than_nested()}\n")

summary()
