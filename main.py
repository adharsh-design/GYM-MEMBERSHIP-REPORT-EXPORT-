from datetime import datetime
from dateutil.relativedelta import relativedelta
import os
from report import load_member_data,save_member_data,calculate_data,generate_csv_report

try:
    members = load_member_data("gym.txt")
except FileNotFoundError as e:
    print("File not found:", e)
def members_registration():
     Name = input("enter name ")
     START_DATE = input("Enter joining date (DD-MM-YYYY): ")
     start_date = datetime.strptime(START_DATE, "%d-%m-%Y")
     BATCHES = ["MORNING","EVENING",]
     while True:
         batch = input("choose trainer batch ").upper()
         if batch in BATCHES:
             print("batch fixed")
             break
         else:
             print("only choose mentioned plans")
     valid_plans = ["MONTHLY","QUARTERLY","YEARLY"]
     while True:
         plan = input("choose plan (MONTHLY/QUARTERLY/YEARLY): ").upper()
         if plan in valid_plans:
             print("validated")
             break
         else:
             print("choose correct plan as mentioned ")
                  
     last_id = members[-1]["MEMBER_ID"][1:]
     last_id = int(last_id)
     last_id += 1
     last_id = str(last_id)
     member_id = "G" + last_id.zfill(3)
     amount = 0
     if plan == "MONTHLY":
         amount = 800
     elif plan == "QUARTERLY":
         amount = 2400
     else:
         amount = 9600
     NEW_MEMBER_DATA = {
    "MEMBER_NAME": Name,
    "MEMBER_ID": member_id,
    "PLAN": plan,
    "AMOUNT": amount,
    "TRAINER_BATCH": batch,
    "START_DATE": start_date.strftime("%d-%m-%Y"),
    "END_DATE": (start_date + relativedelta(months=1)).strftime("%d-%m-%Y") 
    if plan == "MONTHLY" 
    else (start_date + relativedelta(months=3)).strftime("%d-%m-%Y")
    if plan == "QUARTERLY" 
    else (start_date + relativedelta(years=1)).strftime("%d-%m-%Y")
    }  
     save_member_data("gym.txt",NEW_MEMBER_DATA)   
def view_member_details(members):
    member_id = input("Enter the member ID to view details: ")
    member_found = False
    for member in members:
        if member["MEMBER_ID"] == member_id:
            print("Member Details:")
            print("Name:", member["MEMBER_NAME"])
            print("ID:", member["MEMBER_ID"])
            print("Plan:", member["PLAN"])
            print("Amount:", member["AMOUNT"])
            print("Batch:", member["TRAINER_BATCH"])
            print("Start Date:", member["START_DATE"])
            print("End Date:", member["END_DATE"])
            member_found = True
            break
    if not member_found:
        print("Member not found.")

while True:
    print("\nMenu:")
    print("1. Register a new member")
    print("2. Generate report")
    print("3. Exit")
    if members:
        print("4. View member details")
    choice = input("Enter your choice (1-4): ")
    try:
        choice = int(choice)
    except Exception as e:
        print("Invalid input. Please enter a number between 1 and 4.")
        continue
    if choice == 1:
        members_registration()
        members = load_member_data("gym.txt")
    elif choice == 2:
        total, revenue, monthly, quarterly, yearly = calculate_data(members=members)
        print("Total Members:", total)
        print("Total Revenue:", revenue)
        print("Monthly Members:", monthly)
        print("Quarterly Members:", quarterly)
        print("Yearly Members:", yearly)
        os.makedirs("reports", exist_ok=True)

        today = datetime.now().strftime("%Y-%m-%d")
        filename = f"reports/gym_report_{today}.csv"

        count = 1
        while os.path.exists(filename):
            filename = f"reports/gym_report_{today}_{count}.csv"
            count += 1

        generate_csv_report(members, filename)
        print("Report generated:", filename)
    elif choice == 3:
        print("Exiting the program.")
        break
    elif choice == 4 and members:
        member_id = input("Enter the member ID to view details: ")
        member_found = False
        for member in members:
            if member["MEMBER_ID"] == member_id:
                print("Member Details:")
                print("Name:", member["MEMBER_NAME"])
                print("ID:", member["MEMBER_ID"])
                print("Plan:", member["PLAN"])
                print("Amount:", member["AMOUNT"])
                print("Batch:", member["TRAINER_BATCH"])
                print("Start Date:", member["START_DATE"])
                print("End Date:", member["END_DATE"])
                member_found = True
                break
        if not member_found:
            print("Member not found.")