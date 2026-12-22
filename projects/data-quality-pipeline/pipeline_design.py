



# customers = [
#     {"record_id": "Acme", "active": True, "mrr": 2400},
#     {"record_id": "Nova", "active": True, "mrr": "$5,200"},
#     {"record_id": "Atlas", "active": False},
#     {"record_id": "Pulse", "active": True, "mrr": None},
#     {"record_id": "Vertex", "active": True, "mrr": "-4600"},
#     {"record_id": "Summit", "active": True, "mrr": "2900.50"},
#     {"record_id": "Orion", "active": True, "mrr": True},
#     {"record_id": "Mercury", "active": True, "mrr": 0},
#     {"record_id": "Neptune", "active": True, "mrr": ""},
#     {"record_id": "Titan", "active": True, "mrr": -1200}
# ]

# Lesson 6.8 — Pipeline Testing
# Edge Case Empty Dataset
# customers = []
# empty dataset passes 

# Edge Case2 Unexpected Data Types
customers = [
    {"record_id": "Acme", "active": True, "mrr": [2400]},
    {"record_id": "Nova", "active": True, "mrr": {"amount": 5200}},
    {"record_id": "Atlas", "active": True, "mrr": False},
    {"record_id": "Summit", "active": True, "mrr": "  $2,900.50  "},
    {"record_id": "Mercury", "active": True, "mrr": 0}
]
# Passed 

# Edge Case 3 Duplicate Company Names
# customers = [
#     {"record_id": "Acme", "active": True, "mrr": 2400},
#     {"record_id": "Acme", "active": True, "mrr": -500},
#     {"record_id": "Nova", "active": True, "mrr": 3200}
# ]

def assign_record_ids(customers):
     enumerated = []
     for index, customer in enumerate(customers, start=1):
          customer_copy = customer.copy()
          customer_copy["record_id"] = index
          enumerated.append(customer_copy)
     return enumerated


# 6.7.2 — Initial validation function
# Build a validation log that identifies MRR issues using the given key without modifying the 
# original data.  Log all issues to a validation list of dicts
def initial_validatation(customers):
    # validation log
    validation_log = []
    # Validate business requirements
    for customer in customers:
       mrr = customer.get("mrr")
       reason = None
       recoverable = True

       # Determine rejection reason
       if "mrr" not in customer:
            reason = "Key is missing"
            recoverable = False
       elif mrr is None:
            reason = "Value is None"
            recoverable = False
       elif isinstance(mrr, str):
            reason = "invalid data type"
            recoverable = True
       elif not isinstance(mrr,(int, float)): 
            reason = "invalid data type"
            recoverable = False
       elif isinstance(mrr, bool):
            reason =  "Boolean value not allowed"  
            recoverable = False          
       elif mrr < 0:
            reason = "Negative MRR"
            recoverable = False

       # Process validation result
       if reason is not None:
            record = {
                "record_id": customer.get("record_id"),
                "record_id": customer.get("record_id"),
                "field": "mrr",
                "value": mrr,
                "data_type": type(mrr).__name__,
                "expected_type": "int or float",
                "reason": reason,
                "recoverable": recoverable
            }
            validation_log.append(record)  
       
    return validation_log

def validation_lookup(validation_log):
     lookup_table = {log["record_id"]: log for log in validation_log}
     return lookup_table


# Clean the mrr values 
def clean_mrr(customers, lookup_table):
     cleaned_customers = [] 
     conversion_failures = []
     for customer in customers:
          customer_copy = customer.copy()
          record_id = customer_copy["record_id"]
          if record_id in lookup_table and lookup_table[record_id]["recoverable"]:
               try:                             
                customer_copy["mrr"] = float(customer_copy["mrr"].strip().replace("$", "").replace(",", ""))
               except ValueError as e:
                    failed = {
                         "record_id": customer_copy.get("record_id"),
                         "company": customer_copy.get("company"),
                         "field": "mrr",
                         "value": customer_copy.get("mrr"),
                         "reason": str(e)
                    }
                    conversion_failures.append(failed)
          cleaned_customers.append(customer_copy)
     return cleaned_customers, conversion_failures
          
# Perform the final validation and create final customers dataset 
# and a detailed log of failures
def validate_mrr(cleaned_customers):
     validated_customers = []
     rejected_customers = []
     # create validation log from the cleaned data
     final_validation_log = initial_validatation(cleaned_customers)
     # create look up table based on the final validation log
     final_lookup = validation_lookup(final_validation_log)
     for customer in cleaned_customers:
          record_id = customer["record_id"]
          if record_id in final_lookup:
               rejected_customers.append(final_lookup[record_id])
          else:
              validated_customers.append(customer)


     return validated_customers, rejected_customers

# Summary report to verify pipeline operations
def summary_report(customers, validation_log, validated, rejected, failed):
     report = {}
     # Define each summary data point
     total_records_recieved = len(customers)
     total_initial_issues = len(validation_log)
     failed_conversions = len(failed)
     validated_records = len(validated)
     rejected_records = len(rejected)
     conversion_attempts= len([log["record_id"] for log in validation_log if log["recoverable"]])
     successful_conversions = conversion_attempts - failed_conversions
     acceptance_rate = (validated_records / total_records_recieved) * 100 if total_records_recieved != 0 else 0.0
     unaccounted_records = total_records_recieved - (validated_records + rejected_records)
     report = {
          "total_records_recieved": total_records_recieved,
          "total_initial_issues": total_initial_issues,
          "failed_conversions": failed_conversions,
          "validated_records": validated_records,
          "rejected_records": rejected_records,
          "conversion_attempts": conversion_attempts,
          "successful_conversions": successful_conversions,
          "acceptance_rate": acceptance_rate,
          "unaccounted_records": unaccounted_records
     }
     return report


# Main
enumerated_record = assign_record_ids(customers)
validation_log = initial_validatation(enumerated_record)
lookup_table = validation_lookup(validation_log)
cleaned, failed = clean_mrr(enumerated_record, lookup_table)
validated, rejected = validate_mrr(cleaned)
report = summary_report(enumerated_record, validation_log, validated, rejected, failed)
for key, value in report.items():
          print(f"{key}: {value},")









