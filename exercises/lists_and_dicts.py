from statistics import mean

customers_a = [
    {"name": "Acme", "status": "active", "revenue": 12000},
    {"name": "Globex", "status": "inactive", "revenue": 8000},
    {"name": "Initech", "status": "active", "revenue": 15000},
    {"name": "Umbrella", "status": "active", "revenue": 5000}
]

sales = [
    {"region": "West", "revenue": 12000},
    {"region": "East", "revenue": 8500},
    {"region": "West", "revenue": 15000},
    {"region": "Central", "revenue": 6200},
    {"region": "East", "revenue": 11000},
    {"region": "Central", "revenue": 9800}
]

# api response json
response = {
    "status": "success",
    "data": {
        "customers": [
            {
                "id": 101,
                "name": "Acme",
                "subscription": {
                    "plan": "enterprise",
                    "monthly_cost": 1200,
                    "active": True
                }
            },
            {
                "id": 102,
                "name": "Globex",
                "subscription": {
                    "plan": "standard",
                    "monthly_cost": 400,
                    "active": False
                }
            },
            {
                "id": 103,
                "name": "Initech",
                "subscription": {
                    "plan": "professional",
                    "monthly_cost": 800,
                    "active": True
                }
            },
            {
                "id": 104,
                "name": "Umbrella",
                "subscription": None
            }
        ]
    }
}




# create a new list of customers with over 10,000 in revenue
large_customers = [customer["name"] for customer in customers_a if customer["revenue"] > 10000 and customer["status"] == "active"]

# Using the same customers dataset, create a new list of dictionaries containing:
# - Only active customers.
# - The customer name.
# - Their monthly revenue, calculated from their annual revenue and rounded to two decimal places.
active_customers = [
{
    "name": customer["name"],
    "monthly_revenue": round(customer["revenue"] / 12, 2)
}
for customer in customers_a if customer["status"] == "active"
]

# summarize customers by total customers, number of active customers, 
# combined annual renvene and average annual revue per active customer to 2 decimal places
# @ return a dict
def summarize_customers(customers_a):
    active_revenue = [row["revenue"] for row in customers if row["status"] == "active"]
    active_customers = len(active_revenue)
    average_active_revenue = round(sum(active_revenue) / active_customers, 2) if active_customers else 0

    customer_summary = {
            "total_customers": len(customers_a),
            "active_customers": active_customers,
            "total_active_revenue": sum(active_revenue),
            "average_active_revenue": average_active_revenue
        }
    
    return customer_summary


def transform_customers(response):
    active_customers = [   
        {"customer_id": customer["id"], 
         "name": customer["name"], 
         "plan": customer["subscription"]["plan"], 
         "annual_cost": round(customer["subscription"]["monthly_cost"] * 12, 2)}  

        for customer in response["data"]["customers"]
        if customer["subscription"] and customer["subscription"]["active"]
     
    ]
    return active_customers

# Grouping records using a loop
# A customer wants to group ticket resolution times by department before calculating average resolution times.
tickets = [
    {"department": "IT", "hours": 4},
    {"department": "Finance", "hours": 2},
    {"department": "IT", "hours": 6},
    {"department": "HR", "hours": 3},
    {"department": "Finance", "hours": 8}
]

def group_by_dept(tickets):
    groups = {}
    for row in tickets:
        department = row["department"]
        if department not in groups:
            groups[department] = []
        groups[department].append(row["hours"])
    return groups


def average_resolution_times(tickets):
    groups = group_by_dept(tickets)
    avg_times = {}
    for dept, hours_list in groups.items():
        num_tickets = len(hours_list)
        total_time = sum(hours_list)
        avg_time = round(total_time / num_tickets, 2) 
        avg_times[dept] = avg_time
    return avg_times


# Multiple aggregations
# aggregate ticket_count, total_hours, avg_hours, min_hours, max_hours
# @ return a dict of dicts
def department_performance(tickets):
    groups = group_by_dept(tickets)
    performance = {}
    for dept, hours_list in groups.items():
        num_tickets = len(hours_list)
        total_time = sum(hours_list)
        avg_time = round(total_time / num_tickets, 2) 
        min_hour = min(hours_list)
        max_hour = max(hours_list)
        performance[dept] = {
            "ticket_count": num_tickets,
            "total_hours": total_time,
            "avg_hours": avg_time,
            "min_hours": min_hour,
            "max_hours": max_hour
        }
    return performance

# Ex 5.5
# Group the sales dict by region
def group_by_region(sales):
    regions = {}
    for row in sales:
        region = row["region"]
        if region not in regions:
            regions[region] = []
        regions[region].append(row["revenue"])
    return regions

# Prepare sales performance summary by region
def regional_performance(sales):
    regions = group_by_region(sales)
    regional_summary = {}
    for region, revenue in regions.items():
        sales_count = len(revenue)
        total_revenue = sum(revenue)
        average_revenue = round(total_revenue / sales_count, 2)
        largest_sale = max(revenue)
        smallest_sale = min(revenue)
        regional_summary[region] = {
            "sales_count": sales_count,
            "total_revenue": total_revenue,
            "average_revenue": average_revenue,
            "largest_sales": largest_sale,
            "smallest_sale": smallest_sale
        }
    return regional_summary


# HOMEWORK: 
# A SaaS company wants to understand its monthly recurring revenue (MRR) across customer subscription tiers.
customers_b = [
    {"company": "Acme", "tier": "Enterprise", "mrr": 4500},
    {"company": "Nova", "tier": "Professional", "mrr": 850},
    {"company": "Atlas", "tier": "Enterprise", "mrr": 6200},
    {"company": "Pulse", "tier": "Starter", "mrr": 150},
    {"company": "Vertex", "tier": "Professional", "mrr": 1200},
    {"company": "Orbit", "tier": "Starter", "mrr": 250},
    {"company": "Summit", "tier": "Enterprise", "mrr": 3800}
]


# Group customers_b by tier
def group_by_tier(customers_b):
    tier_groups = {}
    for row in customers_b:
        tier = row["tier"]
        if tier not in tier_groups:
            tier_groups[tier] = []
        tier_groups[tier].append(row["mrr"])
    return tier_groups

def revenue_report(customers_b):
    groups = group_by_tier(customers_b)
    tier_summary = {}
    for tier, mrr in groups.items():
        customer_count = len(mrr)
        total_mrr = sum(mrr)
        average_mrr = round(total_mrr / customer_count, 2)
        tier_summary[tier] = {
            "customer_count": customer_count,
            "total_mrr": total_mrr,
            "average_mrr": average_mrr
        }
    return tier_summary


# Week 1 Assessment 

# Data Source
accounts = [
    {"company": "Acme", "industry": "Retail", "active": True, "mrr": 2400},
    {"company": "Nova", "industry": "Technology", "active": True, "mrr": 5200},
    {"company": "Atlas", "industry": "Retail", "active": False, "mrr": 1800},
    {"company": "Pulse", "industry": "Healthcare", "active": True, "mrr": 3100},
    {"company": "Vertex", "industry": "Technology", "active": True, "mrr": 4600},
    {"company": "Orbit", "industry": "Retail", "active": True, "mrr": 1600},
    {"company": "Summit", "industry": "Healthcare", "active": False, "mrr": 2900},
    {"company": "Horizon", "industry": "Healthcare", "active": True, "mrr": 3900}
]

# Filtering
# Return a list containing only active customer accounts, preserving all original fields
def filter_active_accounts(accounts):
    active_customers = [
    {
        "company": account["company"],
        "industry": account["industry"],
        "active": account["active"],
        "mrr": account["mrr"]
    }
        for account in accounts if account["active"] == True
    ]

    return active_customers

#print(filter_active_accounts(accounts))

# Transforming
# Return a list of dictionaries containing only the company name, industry and annual recurring revenue (ARR)
def transform_accounts(accounts):
    active_accounts = filter_active_accounts(accounts)
    
    transformed_accounts = [
        {
            "company": account["company"],
            "industry": account["industry"],
            "arr": round(account["mrr"] * 12, 2)
        }
        for account in active_accounts
    ]
    return transformed_accounts
#print(transform_accounts(accounts))

# Grouping
# Group the annual recurring revenue of active customers by industry.
def group_by_industry(accounts):
    transformed_accounts = transform_accounts(accounts)
    grouped_accounts = {}
    for row in transformed_accounts:
        industry = row["industry"]
        if industry not in grouped_accounts:
            grouped_accounts[industry] = []
        grouped_accounts[industry].append(row["arr"])
    return grouped_accounts

#print(group_by_industry(accounts))

# Aggregation
# Generate a nested dictionary containing the following metrics for each industry:
# number of active customers, total annual recurring revenue, 
def industry_performance(accounts):
    grouped_accounts = group_by_industry(accounts)
    industry_summary = {}
    for industry, arr in grouped_accounts.items():
        customer_count = len(arr)
        total_arr = sum(arr)
        average_arr = round(total_arr / customer_count, 2)
        highest_arr = max(arr)
        lowest_arr = min(arr)
        industry_summary[industry] = {
            "customer_count": customer_count,
            "total_arr": total_arr,
            "average_arr": average_arr,
            "highest_arr": highest_arr,
            "lowest_arr": lowest_arr
        }
    return industry_summary



# HOMEWORK Lesson 6

customer_a = {"company": "Atlas"}
customer_b = {"company": "Pulse", "mrr": None}

# predict the output of each statement:
# print(customer_a.get("mrr"))       # A None
# print(customer_b.get("mrr"))       # B None

# print(customer_a.get("mrr", 0))    # C None
# print(customer_b.get("mrr", 0))    # D None


# Morning warmup exercise
subscriptions = [
    {"company": "Acme", "product_id": "P101"},
    {"company": "Nova", "product_id": "P103"},
    {"company": "Atlas", "product_id": "P102"},
    {"company": "Summit", "product_id": "P104"},
    {"company": "Vertex", "product_id": "P101"}
]

products = [
    {"product_id": "P101", "price": 250},
    {"product_id": "P102", "price": 500},
    {"product_id": "P103", "price": 750}
]

def subscription_pricing(subscriptions, products):
    lookup_dict = {product["product_id"]: product["price"] for product in products}
    output = []
    for sub in subscriptions:
        product_id = sub['product_id']
        price = lookup_dict.get(product_id)
        output_dict = {
            "company": sub["company"],
            "price": price
        }
        output.append(output_dict)
    return output

    

# Morning Warmup Exercise
# Dictionary lookups
issues = [
    {"company": "Nova", "priority": "high", "issue": "API failure"},
    {"company": "Atlas", "priority": "low", "issue": "Login error"},
    {"company": "Summit", "priority": "medium", "issue": "Sync delay"}
]
customers = ["Acme", "Nova", "Mercury", "Atlas", "Summit"]

def issues_lookup(issues):
    lookup_table = {issue["company"]: issue for issue in issues}
    nova_issue = lookup_table.get("Nova")
    atlas_priority = lookup_table.get("Atlas")["priority"]
    acme_issue = lookup_table.get("Acme")
    return lookup_table
    

def categorize_customers(customers, lookup_table):
    customer_issues = []
    customers_without_issues = []
    for customer in customers:
        if customer in lookup_table:
            customer_issues.append(lookup_table[customer])
        else:
            customers_without_issues.append(customer)
    return customer_issues, customers_without_issues

lookup_table = issues_lookup(issues)
print(categorize_customers(customers, lookup_table))