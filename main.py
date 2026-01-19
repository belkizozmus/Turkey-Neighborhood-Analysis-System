import functions 



def display_menu():
    print("\n........ Turkey Neighborhood Information System ........")
    print("1. One-to-one Search by Neighborhood Name")
    print("2. Partial Search by Neighborhood Name")
    print("3. List neighborhoods in a province")
    print("4. List neighborhoods in a district")
    print("5. Add a new neighborhood")
    print("6. Delete a neighborhood")
    print("7. Update a neighborhood")
    print("8. Move a neighborhood to another province/district")
    print("9. Plotting")
    print("10. Analyzing")
    print("0. Exit")

def get_sort_choice():
    choice = input("Enter sorting type (I: increasing, D: decreasing): ").strip().upper()
    return choice == "I"

def main():
    filename = "neighborhoods.txt"
    neighborhoods = functions.load_neighborhood_data(filename)

    while True:
        display_menu()
        choice = input("Please enter your option: ").strip()

        if choice == "1":
            name = input("Enter the neighborhood name (exact): ").strip()
            name = functions.change(name)
            functions.search_exact(name, neighborhoods)

        elif choice == "2":
            name = input("Enter the neighborhood name (partial): ").strip()
            name = functions.change(name)
            functions.search_partial(name, neighborhoods)

        elif choice == "3":
            province = input("Enter the province name: ").strip()
            province = functions.change(province)
            ascending = get_sort_choice()
            results = functions.list_by_province(neighborhoods, province, ascending)
            if results:
                print("\nResults:")
                for item in results:
                    print(f"{item[0]} {item[1]} -> {item[2]} -> {item[3]}")
            else:
                print(f"No neighborhoods found in {province}.")

        elif choice == "4":
            province = input("Enter the province name: ").strip()
            province = functions.change(province)
            district = input("Enter the district name: ").strip()
            district = functions.change(district)
            ascending = get_sort_choice()
            results = functions.list_by_district(neighborhoods, province, district, ascending)
            if results:
                print("\nResults:")
                for item in results:
                    print(f"{item[0]} {item[1]} -> {item[2]} -> {item[3]}")
            else:
                print(f"No neighborhoods found in {district}, {province}.")

        elif choice == "5":
            functions.add_neighborhood(neighborhoods, filename)

        elif choice == "6":
            functions.delete_neighborhood(neighborhoods, filename)

        elif choice == "7":
            functions.update_neighborhood(neighborhoods, filename)

        elif choice == "8":
            functions.move_neighborhood(neighborhoods, filename)

        elif choice == "9":
            province = input("Enter province name for plotting: ").strip()
            province = functions.change(province)
            chart_type = input("Enter chart type (B for Bar / P for Pie): ").strip().upper()
            if chart_type == "B":
                functions.plot_bar(neighborhoods, province)
            elif chart_type == "P":
                functions.plot_pie(neighborhoods, province)
            else:
                print("Invalid chart type.")

        elif choice == "10":
            functions.analyzing_data(neighborhoods)

        elif choice == "0":
            print("Saving and exiting...")
            functions.save_neighborhood_data(filename, neighborhoods)
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

    

