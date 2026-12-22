# Week 2 Assessment Exercise
# A SaaS company receives subscription records from its CRM and maintains a separate product pricing catalogue.

# The billing department needs a reliable process that calculates monthly subscription revenue, identifies invalid records and produces a revenue report.

# Your responsibility is to build the Python integration.


# Datasets
# subscriptions = [
#     {"company": "Acme", "plan_id": "P101", "seats": 12, "active": True},
#     {"company": "Nova", "plan_id": "P102", "seats": "8", "active": True},
#     {"company": "Atlas", "plan_id": "P103", "seats": 5, "active": False},
#     {"company": "Summit", "plan_id": "P104", "seats": 10, "active": True},
#     {"company": "Vertex", "plan_id": "P101", "seats": -3, "active": True},
#     {"company": "Pulse", "plan_id": "P102", "seats": None, "active": True},
#     {"company": "Acme", "plan_id": "P103", "seats": 4, "active": True},
#     {"company": "Mercury", "plan_id": "P101", "seats": 0, "active": True},
#     {"company": "Orion", "plan_id": "P102", "seats": True, "active": True},
#     {"company": "Neptune", "plan_id": "P103", "seats": "unknown", "active": True},
#     {"company": "Titan", "plan_id": "P101", "active": True},
#     {"company": "Horizon", "plan_id": "P102", "seats": " 15 ", "active": True}
# ]

# Test with empty dataset
subscriptions = []

# subscriptions = [
#     {"company": "Vertex", "plan_id": "P101", "seats": "-5", "active": True},
#     {"company": "Atlas", "plan_id": "unknown", "seats": 5, "active": False},
#     {"company": "Mercury", "plan_id": "P101", "seats": 0, "active": True},
#     {"company": "Nova", "plan_id": "P102", "seats": "8", "active": True},
#     {"company": "Horizon", "plan_id": "P102", "seats": 15.0, "active": True},
#     {"company": "Summit", "plan_id": "P104", "seats": 10, "active": True},
# ]

plans = [
    {"plan_id": "P101", "plan_name": "Basic", "price_per_seat": 25},
    {"plan_id": "P102", "plan_name": "Professional", "price_per_seat": 50},
    {"plan_id": "P103", "plan_name": "Enterprise", "price_per_seat": 100},
]

# data prep
# - Assign a unique record ID to every subscription.
# - Preserve all original fields.
# - Do not modify the original dataset.
def assign_record_ids(subscriptions):
    enumerated = []
    for index, sub in enumerate(subscriptions, start=1):
        subscriptions_copy = sub.copy()
        subscriptions_copy["record_id"] = index
        enumerated.append(subscriptions_copy)
    return enumerated

# - Build an efficient lookup table from the pricing catalogue.
def pricing_lookup(plans):
    lookup_table = {log["plan_id"]: log for log in plans}
    return lookup_table

def validate_active_subs(ennumerated_subs):
    inactive_subs = []
    active_subs = []
    for log in ennumerated_subs:
        if log["active"]:
                active_subs.append(log)            
        else:
            inactive_subs.append(log)
    return inactive_subs, active_subs

# Validation and transformation
# Inactive subscription	Exclude from billing
# Positive integer seats	Accept
# Zero seats	Accept
# Integer represented as a string	Convert and accept if non-negative
# Negative seats	Reject
# Boolean seats	Reject
# Missing seats field	Reject
# Null seats	Reject
# Unconvertible string	Reject
# Other data types	Reject
# Unknown plan ID	Reject
def initial_validation(active_subs, plans_lookup_table):
    validation_log = []
   
    # Define rejections rules
    for sub in active_subs:  
        seat = sub.get("seats")
        plan_id = sub["plan_id"]
        field = "seats"
        value = seat
        datatype = type(seat).__name__
        expected_type = "int"
        reason = None 
        convertible = True
        if "seats" not in sub:
            reason = "missing key"
            convertible = False
        elif seat is None: 
            reason = "Value is None"
            convertible = False
        elif isinstance(seat, bool):
            reason = "invalid data type"
            convertible = False
        elif isinstance(seat, str):
            reason = "invalid data type"
            convertible = True
        elif not isinstance(seat, int):
            reason = "invalid data type"
            convertible = False        
        elif seat < 0:
            reason = "negative value"
            convertible = False
        if plan_id not in plans_lookup_table:
            field = "plan_id"
            value = plan_id
            datatype = type(plan_id).__name__
            expected_type = "str"
            reason = "plan_id not valid"
            convertible = False

        # Process the validation results 
        # place validated logs in validated and rejected into rejected
        if reason is not None:
            record = {
                "record_id": sub.get("record_id"),
                "plan_id": sub["plan_id"],
                "company": sub["company"],
                "field": field,
                "value": value,
                "data_type": datatype,
                "expected_type": expected_type,
                "reason": reason,
                "convertible": convertible                            
            }
            validation_log.append(record)
    return validation_log

def validation_lookup(validation_log):
    validation_lookup_table = {log["record_id"]: log for log in validation_log}
    return validation_lookup_table

        
# clean the convertible data from the validation_log ds
# if not log the failing logs
# once cleaned merge the plans table on plan_id
def transform_data(active_subs, validation_lookup_table):
    transformed_data= [] # holds the cleaned dataset
    conversion_failures = [] # any possible conversions that fail
    for sub in active_subs:
        record_id = sub["record_id"]
        if record_id in validation_lookup_table and validation_lookup_table[record_id]["convertible"]:
            try:
                sub["seats"] = int(sub["seats"])          
            except ValueError as e:
                failed = {
                    "record_id": sub.get("record_id"),
                    "company": sub.get("company"),
                    "field": "seats",
                    "value": sub.get("seats"),
                    "reason": str(e)
                }
                conversion_failures.append(failed)
        transformed_data.append(sub)
            
    return transformed_data, conversion_failures

# Perform the final cleaning by ommitting rows with issues in the validation_log and 
# create final dataset for analysis and aggregation and a detailed rejected log
def final_validation(transformed_data, plans_lookup_table, validation_lookup_table):
    validated_data = []
    rejected_data = []
    final_validation_log = initial_validation(transformed_data, plans_lookup_table)
    final_validation_lookup = validation_lookup(final_validation_log)
    for sub in transformed_data:
        record_id = sub["record_id"]
        if record_id in final_validation_lookup:
            log_entry = final_validation_lookup[record_id]
            if record_id in validation_lookup_table:
                original_entry = validation_lookup_table[record_id]
                if original_entry["field"] == log_entry["field"]:
                    log_entry["value"] = original_entry["value"]
                    log_entry["data_type"] = original_entry["data_type"]
        # append to rejected dataset
            rejected_data.append(log_entry)
        else:
            validated_data.append(sub)
    print(rejected_data)
    return validated_data, rejected_data

# Calculate the monthly recurring revenue (MRR) for each validated subscription.
def revenue_calculation(validated_data, pricing_lookup_table):
    # Step 1 Merge the plan table with appropriate subscription on plan_id
    billing = []
    for sub in validated_data:
        plan_id = sub["plan_id"]
        pricing_plan = pricing_lookup_table[plan_id]
        mrr = pricing_plan.get("price_per_seat") * sub["seats"]
        merge_data = {
            "record_id": sub["record_id"],
            "company": sub["company"],
            "plan_id": plan_id,
            "seats": sub.get("seats"),
            "plan_name": pricing_plan["plan_name"],
            "price_per_seat": pricing_plan["price_per_seat"],
            "mrr": mrr
           
        }
        billing.append(merge_data)
    return billing

# Management wants to understand revenue performance by subscription plan rather than by individual customer.
# @ return Dictionary grouped by plan name
def revenue_aggregation(billing):
    # Step 1 Group billing entries by plan name
    grouped_by_plan = {}
    revenue_summary = {}
    for entry in billing:
        plan_name = entry["plan_name"]
        if plan_name not in grouped_by_plan:
            grouped_by_plan[plan_name] = []
        grouped_by_plan[plan_name].append(entry)
    #Step 2
    for plan_name, entries in grouped_by_plan.items():
        subscription_count = len(entries)
        total_seats = sum(entry["seats"] for entry in entries)
        total_mrr = sum(entry["mrr"] for entry in entries)
        revenue_summary[plan_name] = {
            "subscription_count": subscription_count,
            "total_seats": total_seats,
            "total_mrr": total_mrr
        }
    return revenue_summary

        
def summary_report(subscriptions, inactive_subs, validated_data, rejected_data, revenue_summary):
    report = {}
    total_recieved = len(subscriptions)
    total_inactive = len(inactive_subs)
    total_accepted = len(validated_data)
    total_rejected = len(rejected_data)
    total_mrr = sum(plan["total_mrr"] for plan in revenue_summary.values())
    acceptance_rate = (total_accepted / total_recieved) * 100 if total_recieved != 0 else 0.0
    unaccounted = total_recieved - (total_inactive + total_accepted + total_rejected)
    report = {
        "total_recieved": total_recieved,
        "total_inactive": total_inactive,
        "total_accepted": total_accepted,
        "total_rejected": total_rejected,
        "total_mrr": total_mrr,
        "acceptance_rate": acceptance_rate,
        "unaccounted": unaccounted
    }
    return report
        

   

# Main
ennumerated_subs = assign_record_ids(subscriptions)
inactive_subs, active_subs = validate_active_subs(ennumerated_subs)
pricing_lookup_table = pricing_lookup(plans)
validation_log = initial_validation(active_subs, pricing_lookup_table)
validation_lookup_table = validation_lookup(validation_log)
transformed_data, failed = transform_data(active_subs, validation_lookup_table)
validated_data, rejected_data = final_validation(transformed_data, pricing_lookup_table, validation_lookup_table)
billing = revenue_calculation(validated_data, pricing_lookup_table)
revenue_summary = revenue_aggregation(billing)
report = summary_report(subscriptions, inactive_subs, validated_data, rejected_data, revenue_summary)
print(report)







