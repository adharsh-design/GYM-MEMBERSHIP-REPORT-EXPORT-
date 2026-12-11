import csv


def load_member_data(file_path):
    with open(file_path, 'r') as file:
        data = file.read()
        lines = data.splitlines()
        members = []
        member = {}

        for line in lines:
            if line == "":
                if member:
                    members.append(member)
                    member = {}
            else:
                key, value = line.split(":", 1)
                member[key] = value

        if member:
            members.append(member)

    return members
def save_member_data(file_path, member):
    with open(file_path, 'a') as file:
        for key, value in member.items():
            file.write(f"{key}:{value}\n")
        file.write("\n")
def calculate_data(members):
    total_members = len(members)
    total_amount = sum(int(member["AMOUNT"]) for member in members)
    monthly_members = sum(1 for member in members if member["PLAN"] == "MONTHLY")
    yearly_plans = sum(1 for member in members if member["PLAN"] == "YEARLY")
    quarterly_plans = sum(1 for member in members if member["PLAN"] == "QUARTERLY")
    return total_members, total_amount, monthly_members, quarterly_plans, yearly_plans
def generate_csv_report(members,filename):
    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ["MEMBER_NAME", "MEMBER_ID", "PLAN", "AMOUNT", "TRAINER_BATCH", "START_DATE", "END_DATE"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for member in members:
            writer.writerow(member)
