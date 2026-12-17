# data = {
#     "wireless_mouse": {
#         "price": 1299,
#         "date": "2026-12-15"
#     },
#     "mechanical_keyboard": {
#         "price": 3499,
#         "date": "2026-12-10"
#     },
#     "usb_c_cable": {
#         "price": 499,
#         "date": "2026-11-20"
#     }
# }

# for d, a in data.items():
#     print(d, a["price"], a["date"])    

import json
def load_data():
    with open("data/product_data.json", "r",encoding="utf-8") as f:
        data = json.load(f)
        return data

data = load_data()

for user_id, products in data.items():
    for product, info in products.items():
        # print(info)
        print(info["price"], ":", product)
        # for date in info.values():
        #     print(date)

# for user_id in data:
#     print(user_id)
#     try:
#         print(user_id["product"])
#     except:
#         break

# data = {
#     "key1" : "v1",
#     "key2" : 500
# }
# for key, value in data.items():
#     print(key," : ",value)

# data = {
#     "book": {"price": 100, "date": "2026-12-15"},
#     "pen": {"price": 20, "date": "2026-12-10"}
# }

# for i, j in data.items():
#     print(i, j["price"])

# print(data["book"]["price"])