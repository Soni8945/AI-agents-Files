def to_jsonprc(method, params, request_id=1):
    return {
        "jsonprc": "2.0",
        "method": method,
        "params":params,
        "id": request_id
    }

data = {"a":5, "b":7}

rpc = to_jsonprc("add_numbers", data)
print(rpc)