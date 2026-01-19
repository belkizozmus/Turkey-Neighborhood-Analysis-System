from matplotlib import pyplot as plt
import math
from collections import Counter
import numpy as num
import locale
locale.setlocale(locale.LC_COLLATE, 'tr_TR.UTF-8')



def change(name):
    name = name.replace("i", "İ")
    name = name.upper()
    return name

# === DATA LOAD & SAVE ===

def load_neighborhood_data(filename):
    neighborhoods = []

    try:
        with open(filename, encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split("->")
                if len(parts) < 2:
                    continue  

                name_parts = parts[0].strip().split()
                neighborhood = " ".join(name_parts[:-1]).strip() 
                province = name_parts[-1].strip()

                district = parts[1].strip()
                subdistrict = parts[2].strip() if len(parts) == 3 else ""

                neighborhoods.append([neighborhood, province, district, subdistrict])
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
    
    return neighborhoods


def save_neighborhood_data(filename, data):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for n in data:
                if len(n) > 3 and n[3]:
                    line = f"{n[0]} {n[1]} -> {n[2]} -> {n[3]}\n"
                else:
                    line = f"{n[0]} {n[1]} -> {n[2]}\n"
                file.write(line)

        print("Neighborhood data saved successfully.")
    except Exception as e:
        print(f"Error saving data: {e}")

# === SEARCH ===

def search_exact(name, data):
    name = change(name)
    results = [entry for entry in data if entry[0] == name]
    if results:
        for r in results:
            print(f"{r[0].upper()} {r[1].upper()} -> {r[2].upper()} -> {r[3].upper()}")
    else:
        print("No matching neighborhood found.")


def search_partial(name, data):
    name = change(name)
    if len(name) < 3:
        print("Please enter at least three characters.")
        return
    results = [entry for entry in data if name in entry[0]]
    if results:
        for r in results:
            print(f"{r[0].upper()} {r[1].upper()} -> {r[2].upper()} -> {r[3].upper()}")
    else:
        print("No matching neighborhood found.")

# === LISTING ===

def list_by_province(data, province, ascending=True):
    province = province.strip().upper()
    result = [line for line in data if province == line[1]]
    return sorted(result, key=lambda item: locale.strxfrm(item[0]), reverse=not ascending)

def list_by_district(data, province, district, ascending=True):
    province = province.strip().upper()
    district = district.strip().upper()
    result = [line for line in data if province == line[1] and district == line[2]] 
    return sorted(result, key=lambda item: locale.strxfrm(item[0]), reverse=not ascending)

#  === ADDING ===
def add_neighborhood(data, filename="neighborhoods.txt"):
    while True:
        new_neighborhood = input("Enter new neighborhood name: ").strip()
        new_neighborhood = change(new_neighborhood)
        province = input("Enter province name: ").strip()
        province = change(province)

        IsDistrict = input("Is it in the district? (yes/no): ").strip().upper()
        IsTown = ""
        if IsDistrict == "YES":
            district = input("Enter district name: ").strip().upper()
            IsTown = input("Is there a town (enter yes or no): ").strip().upper()

            if IsTown == "YES":
                town = input("Enter the town: ").strip()
            elif IsTown == "NO":
                town = f"{district}-DISTRICT CENTER"
            else:
                print("Invalid login. Please enter yes or no.")
                continue

        elif IsDistrict == "NO":
            IsTown = input("Is there a town (enter yes or no): ").strip().upper()

            if IsTown == "YES":
                district = "PROVINCE"
                town = input("Enter the town: ").strip()
            elif IsTown == "NO":
                district = f"{province}-PROVINCE CENTER"
                town = ""
            else:
                print("Invalid login. Please enter yes or no.")
                continue
        else:
            print("Invalid login. Please enter yes or no.")
            continue

        exists = False
        for n in data:
            if (
                n[0] == new_neighborhood and n[1] == province and (n[2] == district or n[2] == f"{province}-PROVINCE CENTER") and (n[3] == town or n[3] == "")
            ):
                exists = True
                break

        if exists:
            print("This neighborhood already exists. Please enter a different one.")
            continue

        new_entry = [new_neighborhood, province, district, town, ""]
        data.append(new_entry)

        try:
            with open(filename, "a", encoding="utf-8") as file:
                if IsTown.upper() == "NO" and IsDistrict.upper() == "NO":
                    file.write(f"{new_neighborhood} {province} -> {district}\n")
                else:
                    file.write(f"{new_neighborhood} {province} -> {district} -> {town}\n")
                print("Neighborhood added successfully.")
        except Exception as e:
            print("Error while writing to file:", e)

        print(f"Neighborhoods in {district}, {province}:")
        for n in data:
            if n[1] == province and n[2] == district and n[3] == town:
                print(n[0])
        break

# === DELETING ===

def delete_neighborhood(data, filename="neighborhoods.txt"):
    while True:
        neighborhood = input("Enter neighborhood name to delete: ")
        neighborhood = change(neighborhood)
        province = input("Enter province name: ").strip().upper()
        province = change(province)

        is_district = input("Is there a district? (yes or no): ").strip().upper()
        district, town = "", ""

        if is_district == "YES":
            district = input("Enter district name: ").strip().replace("i", "İ").upper()
            is_town = input("Is there a town? (yes or no): ").strip().upper()
            town = input("Enter town name: ").strip().replace("i", "İ").upper() if is_town == "YES" else f"{district}-DISTRICT CENTER"

        elif is_district == "NO":
            district = "PROVINCE"
            is_town = input("Is there a town? (yes or no): ").strip().upper()
            if is_town == "YES":
                town = input("Enter town name: ").strip().replace("i", "İ").upper()
            else:
                district = f"{province}-PROVINCE CENTER"

        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
            return

        delete = None
        for n in data:
            if n[0].upper() == neighborhood and n[1].upper() == province and n[2].upper() == district:
                delete = n
                break

        if delete:
            data.remove(delete)
            print(f"Neighborhood '{neighborhood}' deleted from {district}, {province}.")
        else:
            print("No matching neighborhood found.")

        save_neighborhood_data(filename, data)

        again = input("Do you want to delete another neighborhood? (Y/N): ").strip().upper()
        if again != "Y":
            break

# === UPDATING ===
def update_neighborhood(data, filename="neighborhoods.txt"):
    province = input("Enter province name: ").strip().replace("i", "İ").upper()


    is_district = input("Is there a district? (yes or no): ").strip().upper()
    district, town = "", ""
    if is_district == "YES":
        district = input("Enter district name: ").strip().replace("i", "İ").upper()
        is_town = input("Is there a town? (yes or no): ").strip().upper()
        town = input("Enter town name: ").strip().replace("i", "İ").upper() if is_town == "YES" else f"{district}-DISTRICT CENTER"
    elif is_district == "NO":
        district = "PROVINCE"
        is_town = input("Is there a town? (yes or no): ").strip().upper()
        if is_town == "YES":
            town = input("Enter town name: ").strip().replace("i", "İ").upper()
        else:
            district = f"{province}-PROVINCE CENTER"
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
        return

    old_name = input("Enter current neighborhood name: ").strip().replace("i", "İ").upper()
    new_name = input("Enter new neighborhood name: ").strip().replace("i", "İ").upper()

    for n in data:
        if n[0] == old_name and n[1] == province and n[2] == district and n[3] == town:
            n[0] = new_name
            print(f"Neighborhood name updated from {old_name} to {new_name}.")
            save_neighborhood_data(filename, data)
            return

    print("Neighborhood not found.")
    
# === MOVING ===

def move_neighborhood(data, filename="neighborhoods.txt"):

    is_exist = False

    old_province = input("Enter current province: ").strip().replace("i","İ").upper()
    IsOldDistrict = input("Is there a district (enter yes or no): ").strip().upper()
    IsOldTown = ""
    if IsOldDistrict == "YES":
        old_district = input("Enter the district: ").strip().replace("i","İ").upper()
        IsOldTown = input("Is there a town (enter yes or no): ").strip().upper()
        if IsOldTown == "YES":
            old_town = input("Enter the town: ").strip().replace("i","İ").upper()
        elif IsOldTown == "NO":
            old_town = f"{old_district}-DISTRICT CENTER"
        else:
            print("Invalid login. Please enter yes or no.")
            
    elif IsOldDistrict == "NO":
        old_district = "PROVINCE"
        IsOldTown = input("Is there a town (enter yes or no): ").strip().replace("i","İ").upper()
        if IsOldTown == "YES":
            old_town = input("Enter the town: ").strip().replace("i","İ").upper()
        elif IsOldTown == "NO":
            old_district = f"{old_province}-PROVINCE CENTER"
            old_town = ""
        else:
            print("Invalid login. Please enter yes or no.")
          
            
    name = input("Enter neighborhood name to move: ").strip().replace("i","İ").upper()

    for n in data:
        if n[0] == name and n[1] == old_province and n[2] == old_district:
            new_province = input("Enter new province: ").strip().replace("i","İ").upper()
            IsDistrict = input("Is there a district (enter yes or no): ").strip().upper()
            IsTown = ""
            if IsDistrict == "YES":
                district = input("Enter the district: ").strip().replace("i","İ").upper()
                IsTown = input("Is there a town (enter yes or no): ").strip().upper()
                if IsTown == "YES":
                    town = input("Enter the town: ").strip().replace("i","İ").upper()
                    is_exist = True
                elif IsTown == "NO":
                    town = f"{district}-DISTRICT CENTER"
                    is_exist = True
                else:
                    print("Invalid login. Please enter yes or no.")
                    continue

            elif IsDistrict == "NO":
                district = "PROVINCE"
                IsTown = input("Is there a town (enter yes or no): ").strip().upper()
                if IsTown == "YES":
                    town = input("Enter the town: ").strip().replace("i","İ").upper()
                    is_exist = True
                elif IsTown == "NO":
                    district = f"{new_province}-PROVINCE CENTER"
                    town = ""
                    is_exist = True
                else:
                    print("Invalid login. Please enter yes or no.")
                    continue
    if is_exist:
        n[1], n[2], n[3] = new_province, district, town
        print(f"Neighborhood '{name}' moved to {new_province} -> {district} -> {town}.")

        i = 0
        for n in data:
            if n[0] == name and n[1] == old_province and n[2] == old_district:
                data.pop(i)
                if town == "" and district != "":
                    new_data = [name, new_province, district]
                    data.insert(i, new_data)

                elif town != "":
                    new_data = [name, new_province, district, town]
                    data.insert(i, new_data)
            
            i+=1
            
        save_neighborhood_data(filename, data)
        return
    else:
        print("Neighborhood not found.")
        return



# === PLOTTING ===


def plot_bar(data, province_name):
    districts = []
    counts = []

    for entry in data:
        neighborhood = entry[0]
        province = entry[1]
        district = entry[2]
        subdistrict = entry[3]

        if province.lower() == province_name.lower():
            found = False
            for i in range(len(districts)):
                if districts[i] == district:
                    counts[i] += 1
                    found = True
                    break
            if not found:
                districts.append(district)
                counts.append(1)

    if len(districts) == 0:
        print("No neighborhood information found for the province name you entered!")
        return

    plt.figure(figsize=(12, 6))
    plt.bar(districts, counts, color='royalblue', edgecolor='black', width=0.5)
    plt.xticks(rotation=30, ha='right')
    plt.title(f"Number of Neighborhoods in Districts of {province_name} Province", fontsize=14)
    plt.xlabel("District", fontsize=12)
    plt.ylabel("Number", fontsize=12)
    plt.grid(axis='y', alpha=0.7)
    plt.tight_layout()
    plt.show()


def plot_pie(data, province):
    province = province.strip().upper()
    district_counts = {}
    for item in data:
        if item[1].upper() == province:
            district = item[2].upper()
            district_counts[district] = district_counts.get(district, 0) + 1

    if not district_counts:
        print("No neighborhood data found for the specified province.")
        return

    counts = list(district_counts.values())
    labels = list(district_counts.keys())
    total = sum(counts)


    def autopct_format(pct):
        absolute = int(round(pct))
        return f"{absolute}%"

    fig, ax = plt.subplots(figsize=(7, 7))
    wedges, texts, autotexts = ax.pie(
        counts,
        autopct=autopct_format,
        startangle=90
    )

    ax.legend(wedges, labels, title="Districts", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))
    ax.set_title(f"NEIGHBORHOOD DISTRIBUTION IN DISTRICTS OF {province}")
    plt.tight_layout()
    plt.show()

# === ANALYZİNG ===


def analyzing_data(data):
    
    neighborhood_names = [item[0] for item in data]
    name_count=Counter(neighborhood_names)
    most_common_name,name_frequency=name_count.most_common(1)[0]
    print(f"The name that most common neighborhood:{most_common_name} ({name_frequency} times)")
    
    province_names=[item[1] for item in data]
    province_count=Counter(province_names)

    max_province=max(province_count.items() , key=lambda x: x[1])
    min_province=min(province_count.items(), key=lambda x: x[1])
    print(f"Province with most neighbourhoods: {max_province[0]} - ({max_province[1]} neighborhoods)")
    print(f"Province with least neighborhoods: {min_province[0]} - ({min_province[1]} neighborhoods)")

    neighborhood_numbers=list(province_count.values())
    average=num.mean(neighborhood_numbers)
    std_deviation=num.std(neighborhood_numbers)
    print(f"Average number of neighbourhoods per province: {round(average, 3)}") 
    print(f"Standard deviation: {round(std_deviation, 3)}")
    

