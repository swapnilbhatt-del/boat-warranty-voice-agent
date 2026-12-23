import json,re
base="https://api-production-ace1b4c4.up.railway.app/v1/d2c/"
def t(name,desc,pre,props,req,method,path):
    h={"X-Mesa-Soft-Errors":"1"}
    if method=="POST":h["Content-Type"]="application/json"
    return {"name":name,"description":desc,"pre_call_message":pre,
     "parameters":{"type":"object","properties":{k:{"type":"string","description":v} for k,v in props.items()},"required":req},
     "key":"custom_task","value":{"method":method,"param":{k:f"%({k})s" for k in props},"url":base+path,"api_token":"Bearer <CLASS_KEY>","headers":h}}
oid="Order ID, for example BOAT-482301."
T=[
t("verify_customer","Use this first, as soon as the caller has told you both their mobile number and their delivery pincode. It verifies the caller and returns their name and orders. If verified is false, ask for the pincode again; never share order details before verified is true.","Thank you. One moment while I find your orders.",
 {"phone":"Caller's 10-digit mobile number, digits only, for example 9200000301.","pincode":"6-digit delivery pincode the caller says, digits only, for example 560102."},["phone","pincode"],"GET","customers"),
t("get_order_status","Use this when the caller asks where their order is, or when you need the product, delivery date or warranty end date of one order. Call it only after verify_customer, with an order_id from that result.","Let me check that order for you.",
 {"order_id":"Order ID in the format BOAT-482301. If the caller says only the digits, send the digits."},["order_id"],"GET","orders"),
t("check_warranty","Use this after the caller has said which order is faulty and what is wrong with it. It says whether a free replacement is possible. Map the caller's words to one issue value. Do not offer a replacement unless eligible is true.","Let me check your warranty.",
 {"order_id":oid,"issue":"One of: no_sound, not_charging, bluetooth_pairing, battery_drain, physical_damage, water_damage. Use physical_damage if the product is cracked or broken, water_damage if it got wet."},["order_id","issue"],"GET","warranty"),
t("get_pickup_slots","Use this only after check_warranty returned eligible true and the caller wants a replacement. It lists the pickup dates and slots for the caller's pincode. Read the options and let the caller choose. If serviceable is false offer to raise a ticket instead.","Let me see when our courier can pick it up.",
 {"pincode":"6-digit pincode from verify_customer."},["pincode"],"GET","pickup-slots"),
t("book_replacement","Use this only after the caller has picked one pickup date and slot from get_pickup_slots and said a clear yes to the replacement. Read the replacement number back slowly.","Perfect. I am booking your replacement now.",
 {"order_id":oid,"issue":"Same issue value you sent to check_warranty.","pickup_date":"Date the caller chose, in YYYY-MM-DD format, for example 2026-12-24.","slot":"Slot the caller chose: morning, afternoon or evening."},["order_id","issue","pickup_date","slot"],"POST","replacements"),
t("raise_ticket","Use this before any transfer to a human, or when you cannot solve the problem: the caller is angry or asks for a person, the product arrived damaged, the wrong item came, they want a refund, the issue is not covered, or there is no pickup at their pincode. Confirm the summary with the caller first.","I understand. Let me raise this with a specialist right away.",
 {"phone":"Caller's 10-digit mobile number.","reason":"One of: damaged_on_arrival, wrong_item, refund_request, angry_customer, other.","summary":"One or two sentences: what the caller said and what you already tried.","order_id":"Order ID if known, for example BOAT-482303. Leave empty if not known."},["phone","reason","summary"],"POST","tickets"),
]
json.dump(T,open("tools.json","w"),indent=2,ensure_ascii=False)
key=re.search(r"=(\S+)",open("class_key.local.txt").read()).group(1)
open("tools.local.json","w").write(open("tools.json").read().replace("<CLASS_KEY>",key))
print([x["name"] for x in T])
