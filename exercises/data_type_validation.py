
# 6.3 - Data Type Validation
# Learning objective: Identify whether incoming data is of the expected type before performing transformations 
# or calculations.

customers = [
    {"company": "Acme", "mrr": 2400},
    {"company": "Nova", "mrr": "5200"},
    {"company": "Atlas"},
    {"company": "Pulse", "mrr": None},
    {"company": "Vertex", "mrr": -4600},
    {"company": "Summit", "mrr": 2900.50},
    {"company": "Horizon", "mrr": 3900},
    {"company": "Orion", "mrr": True},
    {"company": "Titan", "mrr": False},
    {"company": "Mercury", "mrr": 0},
    {"company": "Neptune", "mrr": ""}
]

# Requirements
# Write a function called validate_mrr(customers) that:
# 1. Initializes an empty list.
# 2. Iterates through the customers.
# 3. Safely retrieves the MRR value using .get().
# 4. Checks whether the value is an integer or float using isinstance().
# 5. Appends the entire customer dictionary if it passes validation.
# 6. Returns the list.

# 6.4 Business Rule Validation
# Modify your validate_mrr() function to enforce two conditions:
# 1. MRR must be an integer or float.
# 2. MRR must be greater than or equal to zero.

# 6.6 — Exception Handling

# 
def validate_mrr(customers):
    validated = []
    rejected_log = []
    # Validate business 
    for customer in customers:
        mrr = customer.get("mrr")
        reason = None
        recoverable = True
        # Determine rejection reason
        if "mrr" not in customer:
            reason = "Key is missing"
        elif mrr is None:
            reason = "Value is None"
        elif not isinstance(mrr,(int, float)): 
            reason = "invalid data type"
        elif isinstance(mrr, bool):
            reason =  "Boolean value not allowed"            
        elif mrr < 0:
            reason = "Negative MRR"
        # Process validation result
        if reason is not None:
            record = {
                "company": customer.get("company"),
                "field": "mrr",
                "value": mrr,
                "data_type": type(mrr).__name__,
                "expected_type": "int or float",
                "reason": reason,
            }
            rejected_log.append(record)       
        else: 
            validated.append(customer)
       
    return validated, rejected_log

# Exercise 6.6.3 — Safe conversion
# Write a function called convert_revenue(revenues) that:
# 1. Initializes two empty lists: converted and rejected.
# 2. Iterates through the revenues.
# 3. Attempts to convert each value using float() inside a try block.
# 4. Appends successful conversions to converted.
# 5. Catches ValueError and appends the original value to rejected.
# 6. Returns both lists.
revenues = ["2400", "5200.50", "unknown", "", "3900"]

def converted_revenue(revenues):
    converted = []
    rejected = []

    for revenue in revenues:
        try:
            convert_to_float = float(revenue)
            converted.append(convert_to_float)
        except ValueError:
            rejected.append(revenue)
    return converted, rejected


# Warm up exercise

customers_2 = [
    {"company": "Acme", "active": True, "mrr": 2400},
    {"company": "Nova", "active": False, "mrr": 5200},
    {"company": "Atlas", "active": True, "mrr": 1800},
    {"company": "Pulse", "active": True, "mrr": 3200},
    {"company": "Vertex", "active": False, "mrr": 4600}
]

def annual_revenue(customers_2):
    revenue = [
        {
            "company": customer["company"],
            "arr": round(customer["mrr"] * 12, 2)
        }
        for customer in customers_2 if customer["active"] == True
    ]
    return revenue
  


